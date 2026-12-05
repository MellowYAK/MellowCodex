"""Persistent execution-supervision control, using the existing V2 plan store.

The monitor is advisory unless the user explicitly enables the bound feedback
transport and the current assistant reply opts in to a safe continuation.
No model statement is accepted as proof of an effect.
"""
from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone

from .contracts import TaskPlan, Evidence
from .persistence import PlanRepository
from .supervision import Observation, assess
from .verifier import verify_plan
from ..store import Conflict
from ..task_lifecycle import bound
from ..bridge_transcript import BridgeTranscript, mcp_conversation_url
from ..progress_guard import stalled_reads


def utc(t):
    return datetime.fromtimestamp(t, timezone.utc)


def packet(text, task_id, version):
    """Only a strict, affirmative continuation protocol can trigger a nudge.

    Free-form incomplete reports, refusals and tool errors are not permission.
    In particular do not search for an affirmative substring in arbitrary text.
    """
    try:
        raw=text.strip()
        if raw.startswith("```json\n") and raw.endswith("\n```"):
            raw=raw[8:-4]
        value=json.loads(raw)
        if not isinstance(value,dict) or set(value)!={"supervisor_status"}:
            return False
        status=value["supervisor_status"]
        return isinstance(status,dict) and type(status.get("plan_version")) is int and status=={
            "task_id":task_id,"plan_version":version,"status":"ready_for_continuation"}
    except (ValueError, TypeError, AttributeError):
        return False


class Supervisor:
    def __init__(self, store):
        self.store=store
        self.plans=PlanRepository(store.path)
        self._schema_ready=False

    def ensure(self):
        if self._schema_ready:return
        self.plans.ensure_schema()
        with self.store.connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS execution_supervision (
                chat_id TEXT PRIMARY KEY, task_id TEXT NOT NULL UNIQUE,
                plan_version INTEGER NOT NULL, revision INTEGER NOT NULL,
                document TEXT NOT NULL)""")
        self._schema_ready=True

    def read(self, chat_id):
        self.ensure()
        with self.store.connect() as db:
            row=db.execute("SELECT * FROM execution_supervision WHERE chat_id=?",(chat_id,)).fetchone()
        if not row:
            return {"chat_id":chat_id,"enabled":False,"state":"not_configured","revision":0}
        return {**json.loads(row["document"]),"chat_id":row["chat_id"],"task_id":row["task_id"],
                "plan_version":row["plan_version"],"revision":row["revision"]}

    def active(self):
        self.ensure()
        with self.store.connect() as db:
            rows=db.execute("SELECT chat_id,document FROM execution_supervision ORDER BY chat_id").fetchall()
        return [r["chat_id"] for r in rows if json.loads(r["document"]).get("enabled")]

    def _save(self, snapshot, **changes):
        state={**snapshot,**changes}
        identity={k:state.pop(k) for k in ("chat_id","task_id","plan_version","revision")}
        with self.store.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            cur=db.execute("""UPDATE execution_supervision SET revision=revision+1,document=?
                WHERE chat_id=? AND task_id=? AND plan_version=? AND revision=?""",
                (json.dumps(state,ensure_ascii=False),identity["chat_id"],identity["task_id"],
                 identity["plan_version"],identity["revision"]))
            if cur.rowcount!=1:
                raise Conflict("Supervisor changed; refresh before acting")
        return {**identity,**state,"revision":identity["revision"]+1}

    def start(self, chat_id, plan_data, request_message_id, *, idle_seconds=30,
              max_no_progress=3,max_feedback=20,automatic_feedback=False,
              remind_index=True,remind_checkpoint=True):
        self.ensure()
        plan=TaskPlan.model_validate(plan_data)
        if plan.version!=1 or not 1<=len(plan.steps)<=40:
            raise ValueError("Use a new version-1 objective with 1–40 bounded steps")
        bound(self.store,chat_id,plan.task_id)
        if not 10<=idle_seconds<=3600 or not 1<=max_no_progress<=10 or not 1<=max_feedback<=100:
            raise ValueError("Invalid supervision limits")
        for step in plan.steps:
            if not any(c.required for c in step.acceptance):
                raise ValueError("Every step needs mandatory acceptance evidence")
        # Only explicit deterministic, recorded-action criteria in this pilot.
        # Arbitrary semantic claims and bare successful exit codes do not qualify.
        for criterion in [c for s in plan.steps for c in s.acceptance]+list(plan.completion_criteria):
            expected=criterion.expected
            equals=expected.get("result_equals")
            if (criterion.verifier_type!="custom" or not expected.get("tool")
                or not isinstance(equals,dict) or not equals
                or not any(k not in ("exit_code","verified","status","success","ok") for k in equals)):
                raise ValueError("Each criterion needs a concrete recorded tool result, not a generic success flag")
        with self.store.connect() as db:
            msg=db.execute("SELECT text,created FROM bridge_messages WHERE chat_id=? AND id=? AND speaker='user'",
                           (chat_id,request_message_id)).fetchone()
        if not msg or plan.goal!=msg[0]:
            raise ValueError("The plan goal must equal the selected original user request")
        current=self.read(chat_id)
        saved=self.plans.read_current(plan.task_id)
        if current.get("task_id")==plan.task_id and saved and saved[0]==plan:
            return current  # idempotent registration, never an implicit resume
        if self.active():
            raise Conflict("One supervisor can own the shared feedback browser at a time; pause the existing one")
        if current["revision"] and (current.get("state")!="done" or current.get("pending_feedback")):
            raise Conflict("A previous objective is unfinished; do not replace it")
        if current["revision"] and msg[1]<=current["request_created"]:
            raise Conflict("A new objective requires a new original user request")
        if saved and saved[0]!=plan:
            raise Conflict("A different plan already exists for the task")
        feedback_url=BridgeTranscript(self.store).remote(chat_id) if automatic_feedback else None
        if automatic_feedback and not mcp_conversation_url("",feedback_url):
            raise ValueError("Save the actual conversation URL before enabling feedback")
        # All dependencies must precede their consuming step for the existing verifier.
        prior=set()
        for step in plan.steps:
            if not set(step.dependencies)<=prior:raise ValueError("Order steps topologically")
            prior.add(step.id)
        for criterion in [c for s in plan.steps for c in s.acceptance]+list(plan.completion_criteria):
            if criterion.expected.get("source_task_id"):bound(self.store,chat_id,criterion.expected["source_task_id"])
        if not saved:self.plans.write_plan(plan,0)
        settings=dict(enabled=True,state="monitoring",request_message_id=request_message_id,request_created=msg[1],
                      idle_seconds=idle_seconds,max_no_progress=max_no_progress,max_feedback=max_feedback,
                      automatic_feedback=bool(automatic_feedback),feedback_url=feedback_url,remind_index=bool(remind_index),
                      remind_checkpoint=bool(remind_checkpoint),total_feedback=0,feedback_since_progress=0,
                      last_feedback_at=None,last_activity_at=time.time(),reply_signature=None,
                      progress_signature=None,pending_feedback=None,verified_steps=[],missing_criteria=[],
                      reason="objective_registered",guidance="",last_feedback_receipt=None)
        if current["revision"]:
            self.plans.append_event("supervision-archived-"+current["task_id"]+"-"+str(current["revision"]),
                current["task_id"],current["plan_version"],"supervision.archived",current)
        with self.store.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            if current["revision"]:
                cur=db.execute("UPDATE execution_supervision SET task_id=?,plan_version=?,revision=revision+1,document=? WHERE chat_id=? AND revision=?",
                    (plan.task_id,plan.version,json.dumps(settings,ensure_ascii=False),chat_id,current["revision"]))
                if cur.rowcount!=1:raise Conflict("Supervisor changed during registration")
            else:
                db.execute("INSERT INTO execution_supervision VALUES(?,?,?,?,?)",
                           (chat_id,plan.task_id,plan.version,1,json.dumps(settings,ensure_ascii=False)))
        return self.read(chat_id)

    def configure(self,chat_id,revision,**settings):
        state=self.read(chat_id)
        if state["revision"]!=revision or revision==0:
            raise Conflict("Read the current supervisor revision")
        if state.get("pending_feedback") and (settings.get("enabled") is True or settings.get("automatic_feedback") is True):
            raise Conflict("Reconcile uncertain feedback before resuming")
        if state.get("state")=="done" and settings.get("enabled") is True:
            raise Conflict("Verified objective is complete")
        if settings.get("enabled") is True and any(c!=chat_id for c in self.active()):raise Conflict("Shared browser supervisor already in use")
        allowed={"enabled","automatic_feedback","idle_seconds","max_no_progress","max_feedback",
                 "remind_index","remind_checkpoint"}
        if set(settings)-allowed:raise ValueError("Unknown supervision setting")
        for name,lo,hi in (("idle_seconds",10,3600),("max_no_progress",1,10),("max_feedback",1,100)):
            if name in settings and (type(settings[name]) is not int or not lo<=settings[name]<=hi):
                raise ValueError("Invalid "+name)
        for key in set(settings)-{"idle_seconds","max_no_progress","max_feedback"}:
            if type(settings[key]) is not bool:raise ValueError("Expected boolean "+key)
        if settings.get("automatic_feedback") is True:
            feedback_url=BridgeTranscript(self.store).remote(chat_id)
            if not mcp_conversation_url("",feedback_url):
                raise ValueError("Save the actual conversation URL before enabling feedback")
            settings["feedback_url"]=feedback_url
        if settings.get("automatic_feedback") is False:
            settings.update(feedback_url=None,recommend_send=False)
        if settings.get("enabled") is False:
            settings.update(state="paused",reason="user_stop",recommend_send=False)
        elif settings.get("enabled") is True:
            settings.update(state="monitoring",reason="user_resume",recommend_send=False)
        return self._save(state,**settings)

    def stop_all(self):
        for chat_id in self.active():
            state=self.read(chat_id)
            self._save(state,enabled=False,state="paused",reason="user_stop",recommend_send=False)

    def plan(self,state):
        current=self.plans.read_current(state["task_id"])
        if not current or current[0].version!=state["plan_version"]:
            raise Conflict("Supervisor plan revision no longer matches")
        return current[0]

    def tasks(self,chat_id):
        with self.store.connect() as db:
            rows=db.execute("SELECT task_id FROM chat_tasks WHERE chat_id=? ORDER BY position",
                            (chat_id,)).fetchall()
        return [self.store.get(r[0]) for r in rows]

    def evidence(self,state,plan,tasks,now):
        """Re-evaluate immutable recorded facts, not the model's summaries.

        A review and exact tool result are required; shell exit alone is not
        enough. Never issue tools, read arbitrary files or synthesize effects.
        """
        criteria=[(s.id,c) for s in plan.steps for c in s.acceptance]
        criteria.extend((plan.steps[-1].id,c) for c in plan.completion_criteria)
        result=[]
        for task in tasks:
            if task["state"]!="done":continue
            review=self.store.latest_event(task["id"],"review_decision")
            verification=self.store.latest_event(task["id"],"verification")
            if not review or review["data"].get("decision")!="approve" or not verification:continue
            if review["seq"]<=verification["seq"] or review["revision"]!=task["revision"]:continue
            if any(not c.get("passed") for c in verification["data"].get("checks",[])):continue
            actions=self.store.actions(task["id"])
            if any(a["state"]=="pending" for a in actions):continue
            attempt=verification["data"].get("attempt_action_ids")
            for action in actions:
                if attempt is not None and action["id"] not in attempt:continue
                payload=action.get("result")
                if action["state"]!="complete" or not isinstance(payload,dict) or payload.get("error") or payload.get("exit_code",0)!=0:continue
                for sid,c in criteria:
                    exp=c.expected
                    if exp.get("source_task_id") and exp["source_task_id"]!=task["id"]:continue
                    if not exp.get("source_task_id"):
                        try:created=datetime.fromisoformat(action["created"]).timestamp()
                        except (ValueError,TypeError):continue
                        if created<state["request_created"]:continue
                    if exp.get("tool")!=action["tool"]:continue
                    if not all(k in payload and type(payload[k]) is type(v) and payload[k]==v for k,v in exp["result_equals"].items()):continue
                    # Current observation of the durable record, rather than
                    # pretending a historic live filesystem check is fresh.
                    ident=hashlib.sha256((plan.task_id+str(plan.version)+sid+c.id+action["id"]).encode()).hexdigest()
                    digest=hashlib.sha256(json.dumps(payload,sort_keys=True,default=str).encode()).hexdigest()
                    result.append(Evidence(evidence_id=ident,task_id=plan.task_id,step_id=sid,
                        source="tool",observed_at=now,tool_call_id=action["id"],content_hash=digest,
                        sanitized_payload={"criterion_id":c.id,"verified":True},
                        provenance={"plan_version":plan.version,"status":"SUCCESS","verified_by":"deterministic",
                                    "source_task_id":task["id"],"source_review_seq":review["seq"]}))
        return result

    def evaluate(self,chat_id,remote=None,now=None):
        state=self.read(chat_id)
        if not state["revision"] or not state["enabled"]:return state
        plan=self.plan(state)
        bound(self.store,chat_id,plan.task_id)
        now=time.time() if now is None else now
        tasks=self.tasks(chat_id)
        current=utc(now)
        evidence=self.evidence(state,plan,tasks,current)
        report=verify_plan(plan,evidence,at=current)
        verified=[sid for sid,ok in report.steps if ok]
        signature=json.dumps([verified,list(report.missing_criteria)],sort_keys=True)
        if signature!=state.get("progress_signature"):
            state=self._save(state,progress_signature=signature,verified_steps=verified,
                             missing_criteria=list(report.missing_criteria),feedback_since_progress=0)
        active=any(t["state"] in ("queued","running","verifying") for t in tasks)
        blocked=any(t["state"] in ("paused","waiting_user","waiting_desktop","waiting_review","failed","cancelled")
                    for t in tasks[-1:])
        pending=any(a["state"]=="pending" for t in tasks for a in self.store.actions(t["id"]))
        if report.completed and not active and not pending and not blocked and not state.get("pending_feedback"):
            return self._save(state,enabled=False,state="done",reason="original_goal_verified",guidance="",recommend_send=False)
        if remote is None:
            if active or pending or blocked:
                phase='working' if active else 'waiting_user' if blocked else 'waiting'
                reason='active_execution' if active else 'task_requires_attention' if blocked else 'unreconciled_action'
                if state.get('state')!=phase or state.get('reason')!=reason or state.get('recommend_send'):
                    state=self._save(state,state=phase,reason=reason,recommend_send=False)
            elif state.get("reason") in ("active_execution","task_requires_attention","unreconciled_action"):
                state=self._save(state,state="monitoring",reason="work_boundary_clear",recommend_send=False)
            return state
        remote=remote or {}
        replies=remote.get("replies") or []
        users=remote.get("user_messages") or []
        reply=replies[-1] if replies else {}
        latest_user=users[-1] if users else {}
        signature=hashlib.sha256(json.dumps([reply.get("id"),reply.get("text"),latest_user.get("id")],ensure_ascii=False).encode()).hexdigest()
        if remote and signature!=state.get("reply_signature"):
            state=self._save(state,reply_signature=signature,last_activity_at=now)
        aligned=bool(reply.get("id") and latest_user.get("id") and reply.get("user_id")==latest_user.get("id"))
        # A fresh human request changes the authorization boundary.
        # Require the original user text or a verified previous feedback receipt.
        anchor=bool(latest_user.get("id") and (latest_user.get("id")==state.get("last_feedback_receipt")
                    or " ".join(str(latest_user.get("text","")).split())==" ".join(plan.goal.split())))
        eligible=aligned and anchor and packet(reply.get("text",""),plan.task_id,plan.version)
        repeated=bool(tasks and stalled_reads(self.store.actions(tasks[-1]["id"])))
        ready=bool(remote.get("composer") and not remote.get("login_required") and not remote.get("conversation_load_error") and not remote.get("overlay"))
        obs=Observation(observed_at=current,last_activity_at=utc(state["last_activity_at"]),
            remote_state="running" if remote.get("generating") else "idle" if ready and aligned else "unknown",
            connected=ready,bound_chat_verified=bool(remote.get("bound_verified")),
            automatic_feedback_authorized=bool(state["automatic_feedback"] and eligible
                and remote.get("url")==state.get("feedback_url") and reply.get("id")!=state.get("last_feedback_reply")),
            repeated_work=repeated,
            enabled=state["enabled"],active_tool=active,awaiting_user_or_approval=blocked,
            pending_effect=pending,pending_feedback=bool(state.get("pending_feedback")),
            user_draft_present=bool(remote.get("draft","").strip()),
            policy_blocked=bool(ready and aligned and not eligible),
            last_feedback_at=utc(state["last_feedback_at"]) if state["last_feedback_at"] else None,
            feedback_since_progress=state["feedback_since_progress"],total_feedback=state["total_feedback"])
        d=assess(plan,evidence,obs,now=current,idle_seconds=state["idle_seconds"],
                 max_no_progress=state["max_no_progress"],max_feedback=state["max_feedback"])
        reason=d.reason
        if ready and aligned and not eligible and reason=="approval_policy_or_rate_limit":
            reason="no_authorized_continuation_signal"
        updates=dict(state=d.state,reason=reason,guidance=d.guidance,verified_steps=verified,
                     missing_criteria=list(d.missing_criteria),recommend_send=d.recommend_send)
        if any(state.get(k)!=v for k,v in updates.items()):
            state=self._save(state,**updates)
        return state

    def reserve_feedback(self,state,reply_id):
        latest=self.read(state["chat_id"])
        if latest["revision"]!=state["revision"] or not latest.get("enabled") or not latest.get("recommend_send"):
            raise Conflict("Feedback recommendation no longer current")
        if latest.get("pending_feedback") or latest.get("last_feedback_reply")==reply_id:
            raise Conflict("Feedback already pending or sent for this reply")
        plan=self.plan(latest)
        message=("Execution Supervisor — continue only the original authorized objective.\n"
            +"Goal: "+plan.goal+"\nRemaining acceptance criteria: "+", ".join(latest["missing_criteria"])
            +"\n"+latest["guidance"]+"\nDo not bypass any refusal, permission, approval or user stop. "
            +"Use existing evidence; no unrelated tests or scope expansion.")
        if plan.constraints:
            message+="\nOriginal plan constraints: "+"; ".join(plan.constraints)
        for step in plan.steps:
            if step.id not in latest["verified_steps"]:
                message+="\nUnfinished step: "+step.objective
                break
        if latest["remind_index"]:message+=" Record actual changed files and dependencies in the existing index."
        if latest["remind_checkpoint"]:message+=" Update the existing continuation/Handoff checkpoint."
        message+=("\nIf and only if further ordinary authorized work is possible and you voluntarily need a continuation, "
            +"use exactly this JSON as your next idle status: "+json.dumps({"supervisor_status":{"task_id":plan.task_id,
             "plan_version":plan.version,"status":"ready_for_continuation"}})+". Otherwise report the actual result or blocker normally.")
        return self._save(latest,pending_feedback={"reply_id":reply_id,"message":message},last_feedback_reply=reply_id,
                          last_feedback_at=time.time(),total_feedback=latest["total_feedback"]+1,
                          feedback_since_progress=latest["feedback_since_progress"]+1,recommend_send=False)

    def delivery(self,chat_id,receipt=None,error=None):
        state=self.read(chat_id)
        if not state.get("pending_feedback"):raise Conflict("No reserved feedback")
        if error or not receipt or not receipt.get("sent") or not receipt.get("pending",{}).get("user_id"):
            return self._save(state,enabled=False,state="attention",reason="feedback_delivery_uncertain",
                              last_error=str(error or "Missing verified receipt")[:300])
        return self._save(state,pending_feedback=None,last_feedback_receipt=receipt.get("pending",{}).get("user_id"),
                          state="waiting",reason="feedback_delivered")
