"""Remote owner approval through the independently enrolled protected broker."""
import time
from ..bridge_transcript import BridgeTranscript, conversation_identity, is_conversation_url
from ..owner_broker import _call
from ..store import Conflict
from .supervisor_chatgpt import (_snapshot,_exchange_prompt,read_mcp_submission,
    approve_mcp_handoff,confirm_mcp_submission)
from .supervisor_reviewer import same_objective

def broker(command,**data):
    result=_call(request=dict(command=command,**data))
    if result.get("ok") is not True or result.get("server_identity_verified") is not True:
        raise Conflict("Protected remote owner authentication unavailable")
    return result

def status():
    try:
        result=broker("remote_review_owner_status")
    except Conflict:
        return dict(supported=False,enrolled=False,owner_verified=False,
                    state="owner_upgrade_required",execution_authorized=False)
    return dict(supported=result.get("supported") is True,enrolled=result.get("enrolled") is True,
        state="ready" if result.get("enrolled") is True else "owner_enrollment_required",
        owner_verified=False,execution_authorized=False)

def active_connector(fingerprint):
    from ..mcp_auth import active_connector_fingerprints
    return fingerprint in active_connector_fingerprints()

def reviewer_binding(service,worker,state):
    record=state.get("reviewer_session") or {}
    transcript=BridgeTranscript(service.store)
    reviewer,url=record.get("reviewer_chat_id"),record.get("reviewer_url")
    worker_url=transcript.remote(worker)
    if (not same_objective(state,record) or record.get("phase")!="ready"
            or not ((record.get("remote_session_created") and record.get("bootstrap_receipt"))
                    or (record.get('selection_mode') in ('saved','manual') and record.get('attachment_observed') is True
                        and record.get('last_user_id') and record.get('last_reply_id')))
            or not reviewer or reviewer==worker or not is_conversation_url(url)
            or not is_conversation_url(worker_url)
            or conversation_identity(worker_url)==conversation_identity(url)
            or transcript.local(worker_url)!=worker
            or transcript.remote(reviewer)!=url or transcript.local(url)!=reviewer):
        raise Conflict("Exact independently observed reviewer session required")
    return record,worker_url

def binding_for(service,worker,revision,operation,fingerprint):
    if not active_connector(fingerprint):
        raise Conflict("Authenticated connector grant unavailable")
    state,packet,digest=_snapshot(service,worker,revision)
    record,worker_url=reviewer_binding(service,worker,state)
    pending=state.get("external_review_pending") or {}
    if pending.get("basis")!=digest or pending.get("context_digest")!=packet["context_digest"]:
        raise Conflict("Prepare current review preview first")
    submission=pending.get("mcp_submission") or {}
    if operation=="share_review":
        if submission or (record.get("review_delivery") or {}).get("review_id")==pending.get("review_id"):
            raise Conflict("Review already submitted or reserved; inspect status")
        preview=_exchange_prompt(state,packet,pending["review_id"])
        submission_id=""
    elif operation=="confirm_review":
        if not submission.get("submission_id") or not submission.get("reviewer_conversation_observed"):
            raise Conflict("No independently observed reviewer submission")
        preview=read_mcp_submission(service,worker)
        submission_id=submission["submission_id"]
    else:
        raise ValueError("Only advisory share or confirmation is supported")
    return dict(operation=operation,worker_chat_id=worker,worker_url=worker_url,
        objective_id=state["task_id"],plan_version=state["plan_version"],
        supervisor_revision=revision,review_id=pending["review_id"],
        context_digest=packet["context_digest"],submission_id=submission_id,
        reviewer_chat_id=record["reviewer_chat_id"],reviewer_url=record["reviewer_url"],
        connector_fingerprint=fingerprint),preview

def request(service,worker,revision,operation,fingerprint):
    capability=status()
    if not capability["enrolled"]:
        return capability
    binding,preview=binding_for(service,worker,revision,operation,fingerprint)
    result=broker("remote_review_prepare",binding=binding)
    if result.get("binding")!=binding or result.get("state")!="pending":
        raise Conflict("Protected owner challenge binding mismatch")
    return dict(ticket=result["ticket"],expires_at=result["expires_at"],binding=binding,
        preview=preview,state="awaiting_owner_authentication",owner_verified=False,
        execution_authorized=False)

def ticket_view(ticket):
    result=broker("remote_review_ticket",ticket=ticket)
    return {k:result[k] for k in ("ticket","binding","state","expires_at")}

def complete(service,ticket,code):
    view=ticket_view(ticket)
    b=view["binding"]
    if view["state"]!="pending":
        raise Conflict("Owner challenge already handled")
    def current():
        return binding_for(service,b["worker_chat_id"],b["supervisor_revision"],
                           b["operation"],b["connector_fingerprint"])[0]
    if current()!=b:
        raise Conflict("Evidence or target changed")
    receipt=broker("remote_review_verify",ticket=ticket,code=code)
    if receipt.get("owner_verified") is not True:
        return dict(state=receipt.get("state","authentication_failed"),owner_verified=False,
                    execution_authorized=False)
    if (receipt.get("ticket")!=ticket or receipt.get("binding")!=b
            or receipt.get("state")!="consumed" or receipt.get("execution_authorized") is not False
            or current()!=b):
        raise Conflict("Owner receipt or current evidence mismatch")
    if b["operation"]=="share_review":
        result=approve_mcp_handoff(service,b["worker_chat_id"],b["supervisor_revision"],
            b["review_id"],b["context_digest"],True,remote_owner_receipt=receipt)
    else:
        result=confirm_mcp_submission(service,b["worker_chat_id"],b["supervisor_revision"],
            b["submission_id"],True,remote_owner_receipt=receipt)
    return dict(state="approved",revision=result["revision"],owner_verified=True,
                execution_authorized=False,remote_sent=False,continuation_authorized=False)

def verify_share_receipt(grant):
    try:
        result=broker("remote_review_ticket",ticket=grant["owner_approval_ticket"])
        return (result.get("state")=="consumed"
            and result.get("binding")==grant.get("remote_owner_binding")
            and result.get("expires_at",0)>time.time()
            and active_connector(result["binding"]["connector_fingerprint"]))
    except (Conflict,KeyError,ValueError):
        return False
