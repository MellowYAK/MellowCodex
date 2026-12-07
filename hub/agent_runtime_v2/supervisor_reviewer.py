"""Independent reviewer creation using the existing browser bridge."""
import asyncio
import re

from ..bridge_transcript import conversation_identity, is_conversation_url
from ..chatgpt_bridge import submitted_text_matches
from ..conversations import Conversations
from ..store import Conflict

BOOTSTRAP = ("You are an independent advisory-only reviewer. Do not execute tools, "
             "grant permissions, resume work or dispatch tasks. Wait for a separately "
             "human-approved evidence packet. Reply with a short acknowledgment only.")

def same_objective(state, record):
    return (state.get("task_id")==record.get("objective_id")
            and state.get("plan_version")==record.get("plan_version"))

def save_record(service, worker, record):
    state=service.read(worker)
    previous=state.get("reviewer_session") or {}
    if not same_objective(state,record) or previous.get("request_id")!=record["request_id"]:
        raise Conflict("Reviewer objective changed; no reassignment")
    return service._save(state,reviewer_session=record)

def idle(controller):
    if (controller.state.get("enabled") or controller.state.get("pending_outbound_text")
            or getattr(controller.bridge,"pending",None)
            or controller.supervisor.feedback_delivery_pending()
            or any(not j.done() for j in controller.engine.jobs.values())):
        raise Conflict("Browser or execution is busy; reconcile existing work")

def exact_target(controller,worker,record,url):
    reviewer=record["reviewer_chat_id"]
    worker_url=controller.transcript.remote(worker)
    if (not is_conversation_url(url) or not is_conversation_url(worker_url)
            or conversation_identity(url)==conversation_identity(worker_url)
            or controller.transcript.remote(reviewer)!=url
            or controller.transcript.local(url)!=reviewer
            or controller.state.get("chat_id")!=reviewer
            or getattr(controller.bridge,"bound_url",None)!=url):
        raise Conflict("Exact distinct reviewer target not observed")
    return url

async def create_reviewer(controller,worker,revision,request_id,user_confirmed):
    if user_confirmed is not True:
        raise ValueError("Explicit human request for an independent reviewer required")
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{8,120}",request_id):
        raise ValueError("Stable request ID required")
    service=controller.supervisor
    state=service.read(worker)
    existing=state.get("reviewer_session")
    if existing and same_objective(state,existing):
        return {"revision":state["revision"],"reviewer_session":existing,
                "reused":True,"execution_authorized":False}
    if (state.get("revision")!=revision or not state.get("enabled")
            or state.get("review_provider")!="chatgpt" or state.get("pending_feedback")):
        raise Conflict("Current active independent supervisor required")
    if not is_conversation_url(controller.transcript.remote(worker)):
        raise Conflict("Verified saved worker link required")
    if controller.engine.lock.locked():
        raise Conflict("Browser busy")
    async with controller.engine.lock:
        state=service.read(worker)
        if state["revision"]!=revision or state.get("reviewer_session"):
            raise Conflict("Reviewer state changed; inspect before creating")
        idle(controller)
        chats=Conversations(service.store)
        source=chats.get(worker)
        reviewer=chats.create(source["project_id"],"ChatGPT ? Advisory reviewer",
            conversation_key="supervisor-reviewer:"+worker+":"+state["task_id"]+":"+str(state["plan_version"]))["id"]
        if reviewer==worker or controller.transcript.remote(reviewer):
            raise Conflict("Existing reviewer reservation requires observation")
        record=dict(request_id=request_id,objective_id=state["task_id"],
                    plan_version=state["plan_version"],reviewer_chat_id=reviewer,
                    phase="opening",reviewer_url=None,bootstrap_receipt=None,
                    remote_session_created=False,execution_authorized=False)
        service._save(state,reviewer_session=record)
        try:
            await asyncio.wait_for(controller.select_context(reviewer),45)
            page=await controller.bridge.read()
            if (page.get("url")!="https://chatgpt.com/" or page.get("user_messages")
                    or page.get("replies") or page.get("draft","").strip()
                    or page.get("generating") or page.get("login_required") or not page.get("composer")):
                raise Conflict("New empty ChatGPT page not observed")
            controller.state["supervisor_feedback"]=True
            controller.save()
            receipt=await controller.bridge.send(BOOTSTRAP)
            user_id=(receipt.get("pending") or {}).get("user_id")
            if not receipt.get("sent") or not user_id:
                raise Conflict("Bootstrap outcome uncertain; do not resend")
            record.update(phase="bootstrap_delivered",bootstrap_receipt=user_id)
            url=getattr(controller.bridge,"bound_url",None)
            if is_conversation_url(url):
                record.update(reviewer_url=exact_target(controller,worker,record,url),remote_session_created=True)
            save_record(service,worker,record)
            try:
                await controller.bridge.wait_reply(40)
            except RuntimeError:
                return {"revision":service.read(worker)["revision"],"reviewer_session":record,
                        "requires_observation":True,"execution_authorized":False}
            return await observe_locked(controller,worker,record)
        except Exception as exc:
            record.update(phase="connection_attention",error=type(exc).__name__)
            saved=save_record(service,worker,record)
            return {"revision":saved["revision"],"reviewer_session":record,
                    "requires_observation":True,"execution_authorized":False}

async def observe_locked(controller,worker,record):
    service=controller.supervisor
    if not record.get("bootstrap_receipt"):
        # Reconcile a send whose receipt was lost at the temporary-to-final
        # ChatGPT URL transition. Inspect only the currently active tab and
        # accept one exact already-submitted bootstrap; never submit again.
        saved=controller.state
        if (saved.get("chat_id")==record["reviewer_chat_id"]
                and saved.get("pending_outbound_text")==BOOTSTRAP
                and saved.get("outbound_stage")=="submission_started"):
            active=await controller.bridge.browser.native_active_tab()
            url=active.get("url") if active else None
            if (is_conversation_url(url)
                    and conversation_identity(url)!=conversation_identity(controller.transcript.remote(worker))
                    and controller.transcript.local(url) in (None,record["reviewer_chat_id"])):
                controller.bridge.tab_id=active["id"]
                controller.bridge.bound_url=None
                page=await controller.bridge.read()
                matches=[m for m in page.get("user_messages") or []
                         if m.get("id") and submitted_text_matches(BOOTSTRAP,m.get("text",""))]
                if (page.get("url")==url and len(matches)==1
                        and len(page.get("user_messages") or [])==1):
                    controller.transcript.link(record["reviewer_chat_id"],url)
                    controller.bridge.bound_url=url
                    controller.bridge.save_binding(url)
                    controller.record_delivery({"sent":True,"pending":{"user_id":matches[0]["id"]}})
                    record={**record,"phase":"bootstrap_delivered",
                            "bootstrap_receipt":matches[0]["id"],"reviewer_url":url,
                            "remote_session_created":True}
                    save_record(service,worker,record)
        # Recover a reservation only when the selected new page is still
        # demonstrably empty. An uncertain send must never be replayed.
        if not record.get("bootstrap_receipt") and (record.get("phase")!="connection_attention"
                or record.get("error")!="Conflict" or getattr(controller.bridge,"pending",None)
                or controller.state.get("pending_outbound_text")):
            raise Conflict("No observed receipt; no resend")
        if not record.get("bootstrap_receipt") and controller.state.get("chat_id")!=record["reviewer_chat_id"]:
            idle(controller)
            await controller.select_context(record["reviewer_chat_id"])
        elif not record.get("bootstrap_receipt") and hasattr(controller.bridge,"tab_id") and controller.bridge.tab_id is None:
            # A Hub restart loses the unlinked blank tab ID. The recorded
            # pre-send Conflict proves no bootstrap was sent; open one new
            # empty page rather than guessing among existing blank tabs.
            await controller.bridge.open_conversation(None)
        if not record.get("bootstrap_receipt"):
            page=await controller.bridge.read()
            if (page.get("url")!="https://chatgpt.com/" or page.get("user_messages")
                or page.get("replies") or page.get("draft","").strip()
                or page.get("generating") or page.get("overlay")
                or page.get("login_required") or not page.get("composer")):
                raise Conflict("Reviewer page is not confirmed empty and ready; no resend")
            receipt=await controller.bridge.send(BOOTSTRAP)
            user_id=(receipt.get("pending") or {}).get("user_id")
            if not receipt.get("sent") or not user_id:
                raise Conflict("Bootstrap outcome uncertain; do not resend")
            record={**record,"phase":"bootstrap_delivered","bootstrap_receipt":user_id}
            save_record(service,worker,record)
    if controller.state.get("chat_id")!=record["reviewer_chat_id"]:
        idle(controller)
        await controller.select_context(record["reviewer_chat_id"])
    page=await controller.bridge.read()
    url=exact_target(controller,worker,record,page.get("url"))
    users,replies=page.get("user_messages") or [],page.get("replies") or []
    receipt=record["bootstrap_receipt"]
    matches=[r for r in replies if r.get("user_id")==receipt and r.get("id") and r.get("text","").strip()]
    if (page.get("generating") or page.get("overlay") or page.get("login_required")
            or not users or users[-1].get("id")!=receipt or len(matches)!=1
            or replies[-1].get("id")!=matches[0]["id"]):
        return {"revision":service.read(worker)["revision"],"reviewer_session":record,
                "requires_observation":True,"execution_authorized":False}
    controller.record_answer({**matches[0],"fingerprint":matches[0]["id"]})
    if (getattr(controller.bridge,"pending",None) or {}).get("user_id")==receipt:
        controller.bridge.pending=None
    controller.state.pop("supervisor_feedback",None)
    controller.save()
    record={**record,"phase":"ready","reviewer_url":url,"remote_session_created":True,
            "last_user_id":receipt,"last_reply_id":matches[0]["id"]}
    saved=save_record(service,worker,record)
    return {"revision":saved["revision"],"reviewer_session":record,"execution_authorized":False}

async def observe_reviewer(controller,worker):
    if controller.engine.lock.locked():
        raise Conflict("Browser busy")
    async with controller.engine.lock:
        state=controller.supervisor.read(worker)
        record=state.get("reviewer_session") or {}
        if not same_objective(state,record):
            raise Conflict("No current reviewer")
        if record.get("phase")=="ready":
            return {"revision":state["revision"],"reviewer_session":record,"reused":True,"execution_authorized":False}
        return await observe_locked(controller,worker,record)
