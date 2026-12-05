"""Explicit local semantic review of recorded supervision evidence, never dispatch."""
from __future__ import annotations

import asyncio
import hashlib
import json
import time
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

from .feedback import sanitize
from .supervisor_service import utc
from .verifier import verify_plan
from ..store import Conflict
from ..task_lifecycle import bound


class ReviewDraft(BaseModel):
    model_config = ConfigDict(extra="forbid")
    classification: Literal["incomplete","repeated_reads","scope_review","documentation_pending","blocked","uncertain"]
    explanation: str = Field(min_length=1,max_length=1600)
    next_step_id: str = Field(default="",max_length=96)
    evidence_action_ids: list[str] = Field(default_factory=list,max_length=12)


def basis(service, chat_id):
    state=service.read(chat_id)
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
              "automatic_review":bool(state.get("automatic_review"))}
    digest=hashlib.sha256(json.dumps(identity,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    return state,plan,tasks,digest


def review_status(service,chat_id):
    state=service.read(chat_id)
    saved=state.get("semantic_review")
    if not saved:return None
    try:
        _,_,_,digest=basis(service,chat_id)
    except (Conflict,ValueError,KeyError):
        return {"current":False,"review":saved}
    return {"current":saved.get("basis")==digest,"review":saved}


async def review_plan(engine,service,chat_id,expected_revision):
    initial,plan,tasks,digest=basis(service,chat_id)
    if initial["revision"]!=expected_revision:
        raise Conflict("Refresh the supervision state before requesting review")
    if not initial.get("enabled") or initial.get("pending_feedback"):
        raise Conflict("Paused or uncertain supervision must be reviewed by the user; no model action")
    if engine.lock.locked() or any(not job.done() for job in engine.jobs.values()):
        raise Conflict("An execution is active; no semantic review dispatched")
    from ..model_settings import load_settings
    if not load_settings().inference_enabled:
        raise Conflict("Local inference is disabled; recorded review context is still available")
    async with engine.lock:
        if any(not job.done() for job in engine.jobs.values()):
            raise Conflict("A task started; no semantic review dispatched")
        state,plan,tasks,current_digest=basis(service,chat_id)
        if current_digest!=digest:
            raise Conflict("Objective evidence changed; refresh first")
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
        if report.completed:
            return {"current":True,"review":{"classification":"criteria_verified","explanation":"Recorded mandatory criteria are satisfied; only the existing verifier may mark completion.","next_step_id":"","evidence_action_ids":[],"basis":digest},"advisory_only":True}
        # An ordinary non-packet reply may be inspected locally for meaning,
        # but is never an authorization to resume or propose an executable action.
        ordinary_reply=state.get("reason")=="no_authorized_continuation_signal" or bool(mirrored) or bool(previous and previous.get("classification")!="authorized_continuation_signal")
        if pending or runtime in ("working","blocked") or state.get("state") in ("paused","attention") or (state.get("state")=="waiting_user" and state.get("reason")!="no_authorized_continuation_signal"):
            return {"current":True,"review":{"classification":"blocked","explanation":"Recorded work, approval or an unresolved effect requires attention. No additional action proposed.","next_step_id":"","evidence_action_ids":[],"basis":digest},"advisory_only":True}
        # Supply observed facts and the source-bound assistant excerpt when
        # available. The response is an annotation, not a command or permission.
        messages=[{"role":"system","content":"Review the selected objective and the bounded recorded evidence only. "
                   "Classify incomplete work, repeated reads, possible scope mismatch, missing documentation, blocker or uncertainty. "
                   "Do not authorize, execute, resume, or retry anything. Never override a refusal, approval requirement or stop. "
                   "Do not claim completion; the independent verifier decides that. "
                   "Use only action IDs and ready step IDs provided. Leave next_step_id empty for a blocker or uncertainty. "
                   "Return only the requested review schema; no commands."},
                  {"role":"user","content":json.dumps(sanitize(context),ensure_ascii=False)}]
        msg,metrics=await engine.chat(messages,[],think=False,response_tokens=1024,
                                     output_schema=ReviewDraft.model_json_schema(),task_id=None)
        if msg.get("tool_calls"):
            raise ValueError("Semantic review must be tool-free")
        result=ReviewDraft.model_validate_json(msg.get("content","")).model_dump(mode="json")
        latest,_,_,latest_digest=basis(service,chat_id)
        if latest_digest!=digest or not latest.get("enabled") or any(not job.done() for job in engine.jobs.values()):
            raise Conflict("Evidence or execution boundary changed while reviewing; stale result discarded")
        ready={s["id"] for s in context.get("ready_steps",[])}
        known={a["id"] for a in context.get("recent_actions",[])}
        known.update(e["action_id"] for e in context.get("verified_evidence",[]) if e.get("action_id"))
        result["evidence_action_ids"]=[i for i in result["evidence_action_ids"] if i in known]
        if ordinary_reply or result["classification"] in ("blocked","uncertain") or result["next_step_id"] not in ready:
            result["next_step_id"]=""
        result={**sanitize(result),"basis":digest,"model":metrics.get("model"),"recorded_at":time.time(),
                "advisory_only":True}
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
    if (not state.get("enabled") or not state.get("automatic_review")
            or state.get("pending_feedback") or state.get("recommend_send")
            or state.get("state") not in ("monitoring","waiting")
            or state.get("reason") in ("feedback_delivered","unreconciled_action")
            or engine.lock.locked() or any(not job.done() for job in engine.jobs.values())):
        return state
    context=state.get("review_context") or {}
    # The automatic path uses recorded local work only, not external replies.
    # An ordinary, refused, ambiguous, or incomplete external answer is never
    # an automatic model-review trigger or a new continuation authority.
    if (context.get("reply_review") or not context.get("recent_actions")
            or (context.get("advisory") or {}).get("classification") in
               ("blocked","working","criteria_verified",None)):
        return state
    from ..model_settings import load_settings
    if not load_settings().inference_enabled:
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
