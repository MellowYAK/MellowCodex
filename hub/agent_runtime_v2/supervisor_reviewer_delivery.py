"""One owner-approved exchange with the exact browser-backed reviewer."""
import re
import time
from ..store import Conflict
from ..bridge_transcript import BridgeTranscript
from .supervisor_chatgpt import _snapshot,_exchange_prompt,submit_mcp_handoff
from .supervisor_remote_owner import reviewer_binding,verify_share_receipt
from .supervisor_reviewer import save_record,idle,exact_target,same_objective

def reply_for(page,user_id):
    users,replies=page.get("user_messages") or [],page.get("replies") or []
    if (page.get("generating") or page.get("overlay") or page.get("login_required")
            or not users or users[-1].get("id")!=user_id):
        return None
    matches=[r for r in replies if r.get("user_id")==user_id and r.get("id") and r.get("text","").strip()]
    return matches[0] if len(matches)==1 and replies[-1].get("id")==matches[0]["id"] else None

def review_text(text):
    text=text.strip()
    match=re.fullmatch(r"\x60\x60\x60(?:json)?\s*\n(.*?)\n\x60\x60\x60",text,re.S)
    return match.group(1).strip() if match else text

def approved(service,worker,state,packet,record,fingerprint):
    pending=state.get("external_review_pending") or {}
    grant=pending.get("mcp_handoff") or {}
    b=grant.get("remote_owner_binding") or {}
    if (b.get("operation")!="share_review" or b.get("connector_fingerprint")!=fingerprint
            or b.get("worker_chat_id")!=worker or b.get("worker_url")!=BridgeTranscript(service.store).remote(worker)
            or b.get("objective_id")!=state["task_id"] or b.get("plan_version")!=state["plan_version"]
            or b.get("review_id")!=pending.get("review_id") or b.get("context_digest")!=packet["context_digest"]
            or b.get("reviewer_chat_id")!=record["reviewer_chat_id"] or b.get("reviewer_url")!=record["reviewer_url"]
            or pending.get("mcp_submission") or grant.get("expires_at",0)<=time.time()
            or not verify_share_receipt(grant)):
        raise Conflict("Exact current protected owner approval required")
    return pending,grant

async def send_review(controller,worker,revision,fingerprint):
    service=controller.supervisor
    if controller.engine.lock.locked():
        raise Conflict("Browser busy")
    async with controller.engine.lock:
        state,packet,_=_snapshot(service,worker,revision)
        record,_=reviewer_binding(service,worker,state)
        delivery=record.get("review_delivery") or {}
        pending=state.get("external_review_pending") or {}
        if delivery.get("review_id")==pending.get("review_id") and delivery:
            return dict(revision=state["revision"],reviewer_session=record,reused=True,execution_authorized=False)
        if delivery and delivery.get("state")!="reply_recorded":
            raise Conflict("Previous delivery unresolved; no new message")
        pending,grant=approved(service,worker,state,packet,record,fingerprint)
        idle(controller)
        reviewer,url=record["reviewer_chat_id"],record["reviewer_url"]
        if controller.state.get("chat_id")!=reviewer:
            await controller.select_context(reviewer)
        page=await controller.bridge.read()
        exact_target(controller,worker,record,page.get("url"))
        user_id,reply_id=record.get("last_user_id"),record.get("last_reply_id")
        observed=reply_for(page,user_id)
        if (not observed or observed.get("id")!=reply_id or page.get("draft","").strip()
                or any(page.get(k) for k in ("rate_limited","approval_required","policy_blocked","user_paused"))):
            raise Conflict("Reviewer turn changed; no review sent")
        # Recheck after opening the exact target, then reserve before send.
        current,current_packet,_=_snapshot(service,worker,revision)
        approved(service,worker,current,current_packet,record,fingerprint)
        delivery=dict(review_id=pending["review_id"],context_digest=packet["context_digest"],
                      state="sending",owner_ticket=grant["owner_approval_ticket"])
        record={**record,"review_delivery":delivery}
        reserved=save_record(service,worker,record)
        def authorized():
            latest=service.read(worker)
            if (latest["revision"]!=reserved["revision"] or not latest.get("enabled")
                    or latest.get("pending_feedback") or not verify_share_receipt(grant)
                    or controller.state.get("chat_id")!=reviewer or controller.transcript.remote(reviewer)!=url):
                return False
            try:
                _,p,_=_snapshot(service,worker,latest["revision"])
                return p["context_digest"]==packet["context_digest"]
            except (Conflict,ValueError,KeyError):
                return False
        controller.state["supervisor_feedback"]=True
        controller.save()
        try:
            receipt=await controller.bridge.send(_exchange_prompt(state,packet,pending["review_id"]),
                expected_turn=(url,user_id,reply_id),authorize=authorized)
            sent_id=(receipt.get("pending") or {}).get("user_id")
            if not receipt.get("sent") or not sent_id:
                raise Conflict("Review send outcome uncertain")
            record["review_delivery"]={**delivery,"state":"awaiting_reply","user_id":sent_id}
            save_record(service,worker,record)
        except Exception as exc:
            record["review_delivery"]={**delivery,"state":"send_uncertain","error":type(exc).__name__}
            saved=save_record(service,worker,record)
            return dict(revision=saved["revision"],reviewer_session=record,
                        requires_observation=True,execution_authorized=False)
        # Actual reply can be collected in the existing user-initiated MCP call.
        return dict(revision=service.read(worker)["revision"],reviewer_session=record,
                    reviewer_packet_sent=True,execution_authorized=False,continuation_authorized=False)

async def observe_review(controller,worker):
    service=controller.supervisor
    if controller.engine.lock.locked():
        raise Conflict("Browser busy")
    async with controller.engine.lock:
        state=service.read(worker)
        record=state.get("reviewer_session") or {}
        if not same_objective(state,record):
            raise Conflict("No current reviewer")
        delivery=record.get("review_delivery") or {}
        if delivery.get("state") in ("reply_recorded","reply_not_accepted"):
            return dict(revision=state["revision"],reviewer_session=record,reused=True,execution_authorized=False)
        if not delivery.get("user_id"):
            raise Conflict("No observed review receipt; no replay")
        reviewer=record["reviewer_chat_id"]
        if (controller.state.get("enabled") or controller.state.get("pending_outbound_text")
                or any(not j.done() for j in controller.engine.jobs.values())):
            raise Conflict("Existing work is active")
        if controller.state.get("chat_id")!=reviewer:
            idle(controller)
            await controller.select_context(reviewer)
        page=await controller.bridge.read()
        url=exact_target(controller,worker,record,page.get("url"))
        reply=reply_for(page,delivery["user_id"])
        if not reply:
            return dict(revision=state["revision"],reviewer_session=record,
                        requires_observation=True,execution_authorized=False)
        controller.record_answer({**reply,"fingerprint":reply["id"]})
        if (getattr(controller.bridge,"pending",None) or {}).get("user_id")==delivery["user_id"]:
            controller.bridge.pending=None
        controller.state.pop("supervisor_feedback",None)
        controller.save()
        observation={**delivery,"state":"reply_observed","reply_id":reply["id"],
                     "reviewer_chat_id":reviewer,"reviewer_url":url}
        record={**record,"review_delivery":observation,
                "last_user_id":delivery["user_id"],"last_reply_id":reply["id"]}
        save_record(service,worker,record)
        try:
            result=submit_mcp_handoff(service,worker,observation["review_id"],
                observation["context_digest"],review_text(reply["text"]),browser_receipt=observation)
        except (Conflict,ValueError) as exc:
            record["review_delivery"]={**observation,"state":"reply_not_accepted","error":type(exc).__name__}
            saved=save_record(service,worker,record)
            return dict(revision=saved["revision"],reviewer_session=record,
                        review_state="reply_not_accepted",execution_authorized=False)
        record["review_delivery"]={**observation,"state":"reply_recorded","submission_id":result["submission_id"]}
        saved=save_record(service,worker,record)
        return {**result,"revision":saved["revision"],"reviewer_session":record,"execution_authorized":False}
