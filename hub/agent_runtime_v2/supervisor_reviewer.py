"""Independent reviewer creation using the existing browser bridge."""
import asyncio
import re
import json

from ..bridge_transcript import (BridgeTranscript, conversation_identity, is_conversation_url,
                                 IDENTITY_PROMPT, parse_identity_report, identity_projection)
from ..chatgpt_bridge import STATE_JS, submitted_text_matches
from ..conversations import Conversations
from ..store import Conflict

LEGACY_BOOTSTRAP = ("You are an independent advisory-only reviewer. Do not execute tools, "
                    "grant permissions, resume work or dispatch tasks. Wait for a separately "
                    "human-approved evidence packet. Reply with a short acknowledgment only.")
BOOTSTRAP = ("You are an independent advisory-only reviewer. Do not execute tools, "
             "grant permissions, resume work or dispatch tasks. Wait for a separately "
             "human-approved evidence packet. " + IDENTITY_PROMPT)

def bootstrap_matches(text):
    # Previously delivered RC25–28 reservations must remain recoverable.
    return submitted_text_matches(BOOTSTRAP,text) or submitted_text_matches(LEGACY_BOOTSTRAP,text)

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

def distinct_from_worker(controller,worker,url):
    worker_url=controller.transcript.remote(worker)
    return not worker_url or (is_conversation_url(worker_url)
        and conversation_identity(url)!=conversation_identity(worker_url))


def exact_target(controller,worker,record,url):
    reviewer=record["reviewer_chat_id"]
    if (not is_conversation_url(url) or reviewer==worker
            or not distinct_from_worker(controller,worker,url)
            or controller.transcript.remote(reviewer)!=url
            or controller.transcript.local(url)!=reviewer
            or controller.state.get("chat_id")!=reviewer
            or getattr(controller.bridge,"bound_url",None)!=url):
        raise Conflict("Exact distinct reviewer target not observed")
    return url

def reviewer_records(service):
    service.ensure()
    with service.store.connect() as db:
        return [(row[0],json.loads(row[1])) for row in db.execute(
            "SELECT chat_id,document FROM execution_supervision")]


def reviewer_available(service,worker,reviewer):
    if reviewer==worker:return False
    chats=Conversations(service.store)
    target=chats.get(reviewer)
    if target['project_id']!=chats.get(worker)['project_id'] or target.get('archived') or target['turns']:
        return False
    if service.read(reviewer).get('revision'):return False
    session=BridgeTranscript(service.store).session(reviewer) or {}
    if session.get('enabled') or session.get('pending_outbound_text') or session.get('supervisor_feedback'):
        return False
    for owner,s in reviewer_records(service):
        if owner==worker:continue
        r=s.get('reviewer_session') or {};d=r.get('review_delivery') or {}
        if r.get('reviewer_chat_id')==reviewer and (
                s.get('state') not in ('done','cancelled','deleted')
                or (d and d.get('state')!='reply_recorded')
                or r.get('phase')!='ready'):
            return False
    return True


def reviewer_candidates(service,worker):
    transcript=BridgeTranscript(service.store)
    with service.store.connect() as db:
        ids={r[0] for r in db.execute("SELECT chat_id FROM external_chat_bindings WHERE conversation_key LIKE 'supervisor-reviewer:%' OR conversation_key LIKE 'supervisor-reviewer-link:%'")}
    for _,s in reviewer_records(service):
        r=s.get('reviewer_session') or {}
        if r.get('phase')=='ready' and r.get('reviewer_chat_id'):ids.add(r['reviewer_chat_id'])
    result=[]
    for reviewer in sorted(ids):
        try:
            url=transcript.remote(reviewer)
            if (is_conversation_url(url) and transcript.local(url)==reviewer
                    and reviewer_available(service,worker,reviewer)):
                result.append(dict(chat_id=reviewer,url=url,title=Conversations(service.store).get(reviewer)['title']))
        except (KeyError,ValueError,Conflict):
            continue
    return result


async def select_reviewer_context(controller,reviewer,*,existing_only=False):
    if controller.transcript.connection(reviewer)['transport']=='mcp':
        return await controller.select_context(reviewer,feedback_only=True,existing_only=existing_only)
    if existing_only:return await controller.select_context(reviewer,existing_only=True)
    return await controller.select_context(reviewer)


def can_replace(state):
    r=state.get('reviewer_session') or {};d=r.get('review_delivery') or {}
    pending=state.get('external_review_pending') or {}
    return (not r or (r.get('phase')=='ready' and (not d or d.get('state')=='reply_recorded')
                      and not pending.get('mcp_handoff') and not pending.get('mcp_submission')))


async def attach_locked(controller,worker,record):
    service=controller.supervisor
    reviewer=record['reviewer_chat_id']
    if not reviewer_available(service,worker,reviewer):
        raise Conflict('Reviewer is no longer available')
    idle(controller)
    await asyncio.wait_for(select_reviewer_context(controller,reviewer),45)
    page=await controller.bridge.read()
    exact_target(controller,worker,record,page.get('url'))
    if page.get('url')!=record['reviewer_url']:raise Conflict('Selected reviewer URL changed')
    users=page.get('user_messages') or [];replies=page.get('replies') or []
    u=users[-1] if users else {};r=replies[-1] if replies else {}
    if (page.get('generating') is not False or not page.get('composer') or page.get('draft','').strip()
            or any(page.get(k) for k in ('overlay','login_required','rate_limited','approval_required','policy_blocked','user_paused','conversation_load_error'))
            or not u.get('id') or not r.get('id') or r.get('user_id')!=u['id'] or not r.get('text','').strip()):
        raise Conflict('Exact idle reviewer turn not observed')
    record={**record,'phase':'ready','attachment_observed':True,
            'last_user_id':u['id'],'last_reply_id':r['id']}
    saved=save_record(service,worker,record)
    return dict(revision=saved['revision'],reviewer_session=record,execution_authorized=False)


async def create_reviewer(controller,worker,revision,request_id,user_confirmed,mode='auto',target=None):
    if user_confirmed is not True:
        raise ValueError("Explicit human request for an independent reviewer required")
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{8,120}",request_id):
        raise ValueError("Stable request ID required")
    service=controller.supervisor
    state=service.read(worker)
    existing=state.get("reviewer_session")
    if mode not in ('auto','saved','manual') or (mode!='auto' and not isinstance(target,str)):
        raise ValueError('Choose automatic creation, a saved reviewer or exact URL/ID')
    if existing and same_objective(state,existing) and (
            existing.get('request_id')==request_id or mode=='auto'):
        return {"revision":state["revision"],"reviewer_session":existing,
                "reused":True,"execution_authorized":False}
    # Explicit URL recovery of the same delivered bootstrap is not replacement.
    recovery=bool(mode=='manual' and existing and same_objective(state,existing)
        and existing.get('bootstrap_receipt') and existing.get('phase') in ('bootstrap_delivered','connection_attention')
        and not existing.get('review_delivery') and not (state.get('external_review_pending') or {}).get('mcp_handoff')
        and not (state.get('external_review_pending') or {}).get('mcp_submission'))
    if recovery:
        if state.get('revision')!=revision or not state.get('enabled') or state.get('review_provider')!='chatgpt' or state.get('pending_feedback'):
            raise Conflict('Current active independent supervisor required')
        requested=target.strip()
        if requested==existing['reviewer_chat_id']:
            requested=controller.transcript.remote(requested)
        if not is_conversation_url(requested) or not distinct_from_worker(controller,worker,requested):
            raise Conflict('Supply the exact URL of the original reviewer')
        if controller.engine.lock.locked():raise Conflict('Browser busy')
        async with controller.engine.lock:
            current=service.read(worker)
            if current['revision']!=revision or current.get('reviewer_session')!=existing:
                raise Conflict('Reviewer state changed; inspect before recovering')
            return await observe_locked(controller,worker,dict(existing),requested_url=requested)
    if not can_replace(state):
        raise Conflict('Reconcile existing reviewer and owner approval before changing selection')
    if (state.get("revision")!=revision or not state.get("enabled")
            or state.get("review_provider")!="chatgpt" or state.get("pending_feedback")):
        raise Conflict("Current active independent supervisor required")
    if controller.engine.lock.locked():
        raise Conflict("Browser busy")
    async with controller.engine.lock:
        state=service.read(worker)
        if state["revision"]!=revision or not can_replace(state):
            raise Conflict("Reviewer state changed; inspect before creating")
        idle(controller)
        chats=Conversations(service.store)
        source=chats.get(worker)
        if mode!='auto':
            target=target.strip()
            if mode=='saved':
                match=next((x for x in reviewer_candidates(service,worker) if x['chat_id']==target),None)
                if not match:raise Conflict('Saved reviewer not available')
                reviewer,url=match['chat_id'],match['url']
            elif is_conversation_url(target):
                url=target
                reviewer=controller.transcript.local(url)
                if not reviewer:
                    if not distinct_from_worker(controller,worker,url):raise Conflict('Worker cannot be its own reviewer')
                    reviewer=chats.create(source['project_id'],'ChatGPT advisory reviewer',
                        conversation_key='supervisor-reviewer-link:'+conversation_identity(url))['id']
                    controller.transcript.link(reviewer,url)
                else:url=controller.transcript.remote(reviewer)
            else:
                reviewer=target;url=controller.transcript.remote(reviewer)
            if (not is_conversation_url(url) or not distinct_from_worker(controller,worker,url)
                    or controller.transcript.local(url)!=reviewer
                    or not reviewer_available(service,worker,reviewer)):
                raise Conflict('Exact available distinct reviewer required')
            record=dict(request_id=request_id,objective_id=state['task_id'],plan_version=state['plan_version'],
                reviewer_chat_id=reviewer,reviewer_url=url,phase='attaching',selection_mode=mode,
                remote_session_created=False,bootstrap_receipt=None,execution_authorized=False)
            service._save(state,reviewer_session=record,external_review_pending=None,
                          semantic_review=None,semantic_review_attempt=None)
            try:return await attach_locked(controller,worker,record)
            except Exception as exc:
                saved=save_record(service,worker,{**record,'phase':'connection_attention','error':type(exc).__name__})
                return dict(revision=saved['revision'],reviewer_session=saved['reviewer_session'],
                            requires_observation=True,execution_authorized=False)
        reviewer=chats.create(source["project_id"],"ChatGPT ? Advisory reviewer",
            conversation_key="supervisor-reviewer:"+worker+":"+state["task_id"]+":"+str(state["plan_version"]))["id"]
        if reviewer==worker or controller.transcript.remote(reviewer):
            raise Conflict("Existing reviewer reservation requires observation")
        record=dict(request_id=request_id,objective_id=state["task_id"],
                    plan_version=state["plan_version"],reviewer_chat_id=reviewer,
                    phase="opening",selection_mode="auto",reviewer_url=None,bootstrap_receipt=None,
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
            save_record(service,worker,record)
            url=getattr(controller.bridge,"bound_url",None)
            if is_conversation_url(url) and controller.transcript.remote(reviewer)==url:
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

async def resolve_bootstrap_binding(controller,worker,record,*,requested_url=None):
    """Bind a delivered bootstrap to its own original browser target.

    A receipt can precede the final URL. Never create a replacement tab, infer
    a worker URL, or resend the bootstrap to repair that transition.
    """
    bridge=controller.bridge
    reviewer=record["reviewer_chat_id"]
    receipt=record["bootstrap_receipt"]
    saved=controller.transcript.remote(reviewer)
    if saved:
        if requested_url and requested_url!=saved:
            raise Conflict("Explicit URL differs from the saved reviewer")
        if not distinct_from_worker(controller,worker,saved) or controller.transcript.local(saved)!=reviewer:
            raise Conflict("Saved reviewer identity conflicts")
        # Durable reciprocal binding is independent of live browser readiness.
        if record.get("reviewer_url")!=saved or not record.get("remote_session_created"):
            record.update(reviewer_url=saved,remote_session_created=True,phase="bootstrap_delivered")
            save_record(controller.supervisor,worker,record)
        if controller.state.get("chat_id")!=reviewer:
            idle(controller)
            await select_reviewer_context(controller,reviewer,existing_only=bool(requested_url))
        elif getattr(bridge,"bound_url",None)!=saved or (hasattr(bridge,"tab_id") and bridge.tab_id is None):
            idle(controller)
            # The current local chat can already be selected after restart.
            # Restore only its exact saved remote conversation.
            await bridge.open_conversation(saved,existing_only=bool(requested_url))
        return await bridge.read()

    session=controller.transcript.session(reviewer) or {}
    target=session.get("outbound_target_id")
    instance=session.get("outbound_browser_instance")
    if controller.state.get("chat_id")!=reviewer:
        idle(controller)
    if (not session.get("supervisor_feedback") or session.get("outbound_stage")!="submission_started"):
        raise Conflict("Original reviewer bootstrap session unavailable")
    if not requested_url and (not target or not instance):
        raise Conflict("Original reviewer bootstrap target unavailable; select its exact existing URL")
    inventory=await bridge.browser.tabs()
    if requested_url:
        # Explicitly selected existing locator still requires the exact receipt
        # below. No active-tab inference or opening a duplicate conversation.
        matches=[t for t in inventory.get("tabs",[]) if t.get("url")==requested_url and t.get("available",True)]
    else:
        if getattr(bridge.browser,"instance",None)!=instance:
            raise Conflict("Original reviewer browser instance changed; select its exact existing URL")
        matches=[t for t in inventory.get("tabs",[]) if t.get("id")==target]
    if len(matches)!=1:
        raise Conflict("Original reviewer tab unavailable or ambiguous; select its exact existing URL")
    target=matches[0]["id"]
    page=bridge.browser.tab_refs.get(target)
    url=matches[0].get("url")
    if (not page or page.is_closed() or page.url!=url or not is_conversation_url(url)
            or not distinct_from_worker(controller,worker,url)
            or controller.transcript.local(url) not in (None,reviewer)):
        raise Conflict("Original reviewer URL not yet available or conflicts")
    observed=await asyncio.wait_for(page.evaluate(STATE_JS),8)
    users=observed.get("user_messages") or []
    if (page.is_closed() or page.url!=url or observed.get("url")!=url
            or len(users)!=1 or users[0].get("id")!=receipt
            or not bootstrap_matches(users[0].get("text",""))
            or any(observed.get(k) for k in ("login_required","conversation_load_error","policy_blocked","user_paused"))):
        raise Conflict("Original exact bootstrap receipt not observed")
    # The existing transcript transaction rejects ownership conflicts.
    controller.transcript.link(reviewer,url)
    if controller.state.get("chat_id")==reviewer:
        bridge.tab_id=target
        bridge.bound_url=url
        bridge.save_binding(url)
    else:
        await select_reviewer_context(controller,reviewer,existing_only=True)
    record.update(reviewer_url=url,remote_session_created=True,phase="bootstrap_delivered")
    record.pop("error",None)
    save_record(controller.supervisor,worker,record)
    return await bridge.read()


async def observe_locked(controller,worker,record,*,requested_url=None):
    service=controller.supervisor
    if not record.get("bootstrap_receipt"):
        # Reconcile a send whose receipt was lost at the temporary-to-final
        # ChatGPT URL transition. Inspect only the currently active tab and
        # accept one exact already-submitted bootstrap; never submit again.
        saved=controller.state
        if (saved.get("chat_id")==record["reviewer_chat_id"]
                and bootstrap_matches(saved.get("pending_outbound_text",""))
                and saved.get("outbound_stage")=="submission_started"):
            active=await controller.bridge.browser.native_active_tab()
            url=active.get("url") if active else None
            if (is_conversation_url(url)
                    and distinct_from_worker(controller,worker,url)
                    and controller.transcript.local(url) in (None,record["reviewer_chat_id"])):
                controller.bridge.tab_id=active["id"]
                controller.bridge.bound_url=None
                page=await controller.bridge.read()
                matches=[m for m in page.get("user_messages") or []
                         if m.get("id") and bootstrap_matches(m.get("text",""))]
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
    page=await resolve_bootstrap_binding(controller,worker,record,requested_url=requested_url)
    url=exact_target(controller,worker,record,page.get("url"))
    users,replies=page.get("user_messages") or [],page.get("replies") or []
    receipt=record["bootstrap_receipt"]
    matches=[r for r in replies if r.get("user_id")==receipt and r.get("id") and r.get("text","").strip()]
    if (page.get("generating") or page.get("overlay") or page.get("login_required")
            or not users or users[-1].get("id")!=receipt
            or not bootstrap_matches(users[-1].get("text","")) or len(matches)!=1
            or replies[-1].get("id")!=matches[0]["id"]):
        return {"revision":service.read(worker)["revision"],"reviewer_session":record,
                "requires_observation":True,"execution_authorized":False}
    report=parse_identity_report(matches[0]["text"])
    browser=getattr(controller.bridge,"browser",None)
    evidence=identity_projection(record["reviewer_chat_id"],url,report,
        browser=dict(url=url,tab_id=getattr(controller.bridge,"tab_id",None),
                     browser_instance=getattr(browser,"instance",None),
                     bootstrap_receipt=receipt,reply_id=matches[0]["id"]))
    # Both paths are compared against the reciprocal link and exact turn.
    # An unavailable model report does not invalidate actual browser evidence.
    controller.record_answer({**matches[0],"fingerprint":matches[0]["id"]})
    record["conversation_identity"]=evidence
    save_record(service,worker,record)
    if evidence["report_status"]=="conflict":
        raise Conflict("Reviewer reported a different conversation identity")
    if (getattr(controller.bridge,"pending",None) or {}).get("user_id")==receipt:
        controller.bridge.pending=None
    controller.state.pop("supervisor_feedback",None)
    controller.save()
    record={**record,"phase":"ready","reviewer_url":url,"remote_session_created":True,
            "last_user_id":receipt,"last_reply_id":matches[0]["id"]}
    record.pop("error",None)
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
        if record.get('selection_mode') in ('saved','manual'):
            return await attach_locked(controller,worker,record)
        try:
            return await observe_locked(controller,worker,record)
        except Exception as exc:
            if not record.get("bootstrap_receipt"):
                raise
            # A browser failure does not erase a recovered durable association.
            current=controller.supervisor.read(worker)
            latest=current.get("reviewer_session") or {}
            if not same_objective(current,record) or latest.get("request_id")!=record.get("request_id"):
                raise
            failed={**latest,"phase":"connection_attention","error":type(exc).__name__}
            if isinstance(exc,Conflict):
                failed["connection_error"]=str(exc)[:240]
            saved=save_record(controller.supervisor,worker,failed)
            return dict(revision=saved["revision"],reviewer_session=failed,
                        requires_observation=True,execution_authorized=False)
