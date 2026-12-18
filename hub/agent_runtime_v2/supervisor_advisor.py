"""Explicit local semantic review of recorded supervision evidence, never dispatch."""
from __future__ import annotations

import asyncio
import hashlib
import json
import time

from .feedback import sanitize
from .supervisor_service import utc
from .verifier import verify_plan
from ..store import Conflict
from ..task_lifecycle import bound


from .supervisor_providers import (
    ReviewDraft, create_provider, prepare_review_context, current_review_context,
)

def basis(service, chat_id):
    state=service.read(chat_id)
    if state.get("supervision_mode")=="simple":raise Conflict("Simple uses no semantic reviewer")
    if not state.get("revision"):
        raise Conflict("Register a plan before requesting semantic review")
    plan=service.plan(state)
    bound(service.store,chat_id,plan.task_id)
    tasks=service.tasks(chat_id)
    with service.store.connect() as db:
        last=db.execute("SELECT id FROM bridge_messages WHERE chat_id=? ORDER BY created DESC,rowid DESC LIMIT 1",(chat_id,)).fetchone()
    # Include immutable task revisions and action IDs/states. Never infer effects
    # from a model's prose or use a semantic result to authorize an action.
    action_stamps=[(a["id"],a["state"]) for t in tasks[-12:] for a in service.store.actions(t["id"])[-20:]]
    identity={"task_id":plan.task_id,"plan_version":plan.version,
              "request_message_id":state["request_message_id"],
              "enabled":state.get("enabled"),"state":state.get("state"),
              "reason":state.get("reason"),"pending_feedback":bool(state.get("pending_feedback")),
              "last_message_id":last[0] if last else None,
              "tasks":[(t["id"],t["revision"],t["state"]) for t in tasks],
              "actions":action_stamps,
              "progress_signature":state.get("progress_signature"),
              "observed_reply_signature":state.get("reply_signature"),
              "worker_observation":service.worker_observation(state),
              "automatic_review":bool(state.get("automatic_review")),
              "review_provider":state.get("review_provider","local"),
              "review_role_prompt":state.get("review_role_prompt",""),
              "supervision_profile":state.get("supervision_profile")}
    digest=hashlib.sha256(json.dumps(identity,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    return state,plan,tasks,digest


def local_review_token(state, digest):
    # Only the local, tool-free advisory route uses this token. Exclude
    # presentation/annotation fields, not configuration or delivery state.
    # The existing evidence basis still binds task revisions, action states,
    # plan, profile and the last mirrored message.
    presentation={"revision","review_context","guidance","semantic_review"}
    stable={k:v for k,v in state.items() if k not in presentation}
    return hashlib.sha256(json.dumps(
        {"basis":digest,"state":stable},sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def local_review_admission(service,chat_id,expected_revision,expected_basis=None):
    state,_,_,digest=basis(service,chat_id)
    if not state.get("enabled") or state.get("pending_feedback"):
        raise Conflict("Paused or uncertain supervision must be reviewed by the user; no model action")
    if state.get("review_provider","local")!="local":
        raise Conflict("Use the selected external review exchange; local inference is not selected")
    if expected_basis is None:
        if state["revision"]!=expected_revision:
            raise Conflict("Refresh the supervision state before requesting review")
    elif (expected_revision>state["revision"] or
          local_review_token(state,digest)!=expected_basis):
        raise Conflict("Objective evidence or review boundary changed; refresh first")
    return state,digest


def review_status(service,chat_id):
    state=service.read(chat_id)
    saved=state.get("semantic_review")
    if not saved:return None
    try:
        _,_,_,digest=basis(service,chat_id)
    except (Conflict,ValueError,KeyError):
        return {"current":False,"review":saved}
    return {"current":saved.get("basis")==digest,"review":saved}


def confirmed_external_annotation(service, chat_id, revision, *, inspection=False):
    """Project only the accepted, evidence-current external annotation.

    No submission awaiting confirmation is eligible. This projection does not
    grant authorization, alter a verifier result or trigger a send. Inspection
    may show bounded untrusted explanation; automated feedback gets only
    structured facts and IDs validated against the original evidence.
    """
    from .supervisor_chatgpt import _snapshot
    state = service.read(chat_id)
    if state.get("revision") != revision:
        raise Conflict("Supervisor changed before annotation projection")
    review = state.get("semantic_review")
    if (not state.get("enabled") or state.get("pending_feedback")
            or state.get("review_provider") != "chatgpt"
            or not isinstance(review, dict)
            or review.get("advisory_only") is not True
            or review.get("source") not in (
                "approved_mcp_handoff", "user_supplied_external_review",
                "openai_api_review")
            or not state.get("external_review_history")
            or state["external_review_history"][-1] != review):
        return None
    try:
        current, packet, digest = _snapshot(service, chat_id, revision)
    except (Conflict, ValueError, KeyError):
        return None
    if (review.get("basis") != digest
            or review.get("context_digest") != packet["context_digest"]
            or not current_review_context(packet, digest)):
        return None
    classification = review.get("classification")
    if classification not in ("incomplete", "repeated_reads", "scope_review",
                              "documentation_pending", "blocked", "uncertain", "no_findings"):
        return None
    known = {a["id"] for a in packet.get("recent_actions", [])}
    known.update(e["action_id"] for e in packet.get("verified_evidence", [])
                 if e.get("action_id"))
    ready = {item["id"] for item in packet.get("ready_steps", [])}
    candidate = review.get("next_step_id", "")
    if classification in ("blocked", "uncertain") or candidate not in ready:
        candidate = ""
    result = {
        "classification": classification,
        "evidence_action_ids": [i for i in review.get("evidence_action_ids", [])
                                if i in known],
        "source": review["source"], "advisory_only": True,
        "current": True, "context_digest": packet["context_digest"],
        "reviewer_identity_verified": False,
    }
    # No external text or recommended action is added to automated messages.
    # The displayed next-step ID is an advisory reference to the original plan.
    if inspection:
        result["explanation"] = sanitize(review.get("explanation", ""))
        result["next_step_id"] = candidate
        result["recorded_at"] = review.get("recorded_at")
    if service.read(chat_id)["revision"] != revision:
        raise Conflict("Supervisor changed during annotation projection")
    return result


def active_observation_jobs(engine,service,tasks):
    """Distinguish a live in-flight action from an unreconciled effect.

    Only the existing local advisory may observe a running job. This is not
    action reconciliation or permission to perform any other effect.
    """
    jobs=getattr(engine,"jobs",{})
    observations=[]
    for task in tasks:
        pending=[a for a in service.store.actions(task["id"]) if a["state"]=="pending"]
        if not pending:
            continue
        job=jobs.get(task["id"])
        if (task["state"]!="running" or job is None or job.done()
                or len(pending)!=1):
            return None
        observations.append((task["id"],pending[0]["id"],job))
    return observations


async def review_plan(engine,service,chat_id,expected_revision,expected_basis=None):
    initial,digest=local_review_admission(service,chat_id,expected_revision,expected_basis)
    admission=local_review_token(initial,digest)
    from ..model_settings import load_settings
    if not load_settings().inference_enabled:
        raise Conflict("Local inference is disabled; recorded review context is still available")
    async with engine.supervisor_review_lock:
        state,plan,tasks,current_digest=basis(service,chat_id)
        if current_digest!=digest or local_review_token(state,current_digest)!=admission:
            raise Conflict("Objective evidence changed; refresh first")
        existing=state.get("semantic_review") or {}
        if existing.get("basis")==digest and existing.get("advisory_only") is True:
            return {"current":True,"review":existing,"revision":state["revision"],
                    "advisory_only":True,"reused_existing_review":True}
        current=utc(time.time())
        evidence=service.evidence(state,plan,tasks,current)
        report=verify_plan(plan,evidence,at=current)
        context=service.review_context(state,plan,tasks,report,evidence)
        mirrored=service.mirrored_reply_review(state)
        previous=(state.get("review_context") or {}).get("reply_review")
        if mirrored:context["reply_review"]=mirrored
        elif previous:context["reply_review"]={**previous,"automatic_send_eligible":False,"historical":True}
        runtime=context["advisory"]["classification"]
        pending=any(a["state"]=="pending" for t in tasks for a in service.store.actions(t["id"]))
        active_observation=(active_observation_jobs(engine,service,tasks)
                            if pending and runtime=="working" else None)
        # A pending action remains unverified. A genuinely live executor may
        # be observed by the explicitly requested tool-free local model;
        # unresolved effects, paused work and automatic reviews stay fenced.
        if report.completed:
            return {"current":True,"review":{"classification":"criteria_verified","explanation":"Recorded mandatory criteria are satisfied; only the existing verifier may mark completion.","next_step_id":"","evidence_action_ids":[],"basis":digest},"advisory_only":True}
        # An ordinary non-packet reply may be inspected locally for meaning,
        # but is never an authorization to resume or propose an executable action.
        ordinary_reply=state.get("reason")=="no_authorized_continuation_signal" or bool(mirrored) or bool(previous and previous.get("classification")!="authorized_continuation_signal")
        if (pending and not active_observation) or runtime == "blocked" or state.get("state") in ("paused","attention") or (state.get("state")=="waiting_user" and state.get("reason")!="no_authorized_continuation_signal"):
            return {"current":True,"review":{"classification":"blocked","explanation":"Recorded work, approval or an unresolved effect requires attention. No additional action proposed.","next_step_id":"","evidence_action_ids":[],"basis":digest},"advisory_only":True}
        # Supply observed facts and the source-bound assistant excerpt when
        # available. The response is an annotation, not a command or permission.
        if active_observation:
            context["review_instruction"]="Observe only the current running task and its unverified in-flight action. Do not propose another action or continuation, infer success or reconcile an effect. Explain the observed boundary."
        provider = create_provider("local", engine=engine)
        provider_context = prepare_review_context(context, digest, include_reply_excerpt=True)
        review_started_at=time.time()
        provider_review = await provider.review(provider_context)
        result = provider_review.draft.model_dump(mode="json")
        latest,_,latest_tasks,latest_digest=basis(service,chat_id)
        if (not current_review_context(provider_context, latest_digest)
                or local_review_token(latest,latest_digest)!=admission
                or not latest.get("enabled") or latest.get("pending_feedback")
                or (active_observation and active_observation_jobs(engine,service,latest_tasks)!=active_observation)):
            raise Conflict("Evidence or execution boundary changed while reviewing; stale result discarded")
        ready={s["id"] for s in context.get("ready_steps",[])}
        known={a["id"] for a in context.get("recent_actions",[])}
        known.update(e["action_id"] for e in context.get("verified_evidence",[]) if e.get("action_id"))
        result["evidence_action_ids"]=[i for i in result["evidence_action_ids"] if i in known]
        if runtime == "working" or ordinary_reply or result["classification"] in ("blocked","uncertain") or result["next_step_id"] not in ready:
            result["next_step_id"]=""
        if active_observation:
            # Keep the execution fence visible even if model prose is wrong.
            # The actual model explanation remains advisory data.
            result["classification"]="blocked"
            result["next_step_id"]=""
        result={**sanitize(result),"basis":digest,"model":provider_review.model,"recorded_at":time.time(),
                "context_digest":provider_context["context_digest"],"context_schema_version":2,
                "advisory_only":True}
        if active_observation:
            result.update(review_started_at=review_started_at,active_work_observation=True,
                active_task_ids=[t for t,_,_ in active_observation],
                active_action_ids=[a for _,a,_ in active_observation],
                execution_authorized=False,continuation_authorized=False,remote_sent=False)
        # CAS the same supervisor record; do not touch feedback budgets,
        # completion, enablement, permissions, transport, or dispatch state.
        saved=service._save(latest,semantic_review=result)
        return {"current":True,"review":result,"revision":saved["revision"],"advisory_only":True}


def automatic_review_key(state):
    """Deduplicate automatic LOCAL annotations independently of polling revisions."""
    context=state.get("review_context") or {}
    identity={
        "task_id":state.get("task_id"),"plan_version":state.get("plan_version"),
        "request_message_id":state.get("request_message_id"),
        "supervision_profile":state.get("supervision_profile"),
        "progress":state.get("progress_signature"),
        "actions":context.get("recent_actions",[]),
        "evidence":context.get("verified_evidence",[]),
        "reply_id":(context.get("reply_review") or {}).get("reply_id"),
    }
    return hashlib.sha256(json.dumps(identity,sort_keys=True,ensure_ascii=False).encode()).hexdigest()


async def maybe_review(engine,service,chat_id):
    """One opted-in, tool-free LOCAL annotation per changed evidence boundary.

    Never calls a remote chat, sends messages or changes the execution decision.
    Automatic attempts are journaled before inference; an error or restart is
    not a reason to replay the same attempt. Explicit review remains available.
    """
    state=service.read(chat_id)
    if (state.get("review_provider","local")!="local"
            or not state.get("enabled") or not state.get("automatic_review")
            or state.get("pending_feedback") or state.get("recommend_send")
            or state.get("state") not in ("monitoring","waiting","working")
            or state.get("reason") in ("feedback_delivered","unreconciled_action")
            ):
        return state
    context=state.get("review_context") or {}
    # The automatic path uses recorded local work only, not external replies.
    # An ordinary, refused, ambiguous, or incomplete external answer is never
    # an automatic model-review trigger or a new continuation authority.
    reply_review=context.get("reply_review") or {}
    if (reply_review.get("reply_id") or not context.get("recent_actions")
            or (context.get("advisory") or {}).get("classification") in
               ("blocked","criteria_verified",None)
            or any(a.get("state")=="pending" for t in service.tasks(chat_id)
                   for a in service.store.actions(t["id"]))):
        return state
    from ..model_settings import load_settings
    if not load_settings().inference_enabled:
        return state
    # The model resource is shared even though the task and review coroutines
    # are independent. Wait for a current inference lease without recording a
    # failed model attempt or replaying a request with unknown outcome.
    from ..resources import Resources
    if any(lease.get("state")=="active" and lease.get("owner_alive")
           for lease in Resources().status()["leases"]):
        return state
    previous=state.get("semantic_review_attempt") or {}
    key=automatic_review_key(state)
    if previous.get("key")==key or time.time()-previous.get("at",0)<60:
        return state
    if previous.get("count",0)>=20:
        return state
    attempt={"key":key,"at":time.time(),"count":previous.get("count",0)+1,"status":"started"}
    claimed=service._save(state,semantic_review_attempt=attempt)
    try:
        async with asyncio.timeout(20):
            result=await review_plan(engine,service,chat_id,claimed["revision"])
        status="annotated" if result.get("revision") else "no_annotation"
    except asyncio.CancelledError:
        raise
    except Exception as exc:
        # No exception contents or credentials persisted, no automatic retry.
        status="unavailable:"+type(exc).__name__
    latest=service.read(chat_id)
    if latest.get("task_id")==state.get("task_id") and latest.get("semantic_review_attempt")==attempt:
        latest=service._save(latest,semantic_review_attempt={**attempt,"status":status})
    return latest
