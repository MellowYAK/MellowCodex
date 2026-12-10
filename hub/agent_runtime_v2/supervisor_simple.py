"""Simple-mode policy using the existing supervisor record and watcher."""
import hashlib
import json
import os
import re
import time
from ..store import Conflict
from ..task_lifecycle import bound
from ..bridge_transcript import BridgeTranscript

QUESTIONS=("completion","remaining","blockers","evidence","scope","loops")
STATUSES=("in_progress","mission_done","blocked","needs_input","uncertain")
def is_simple(s):return s.get("supervision_mode")=="simple"
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def interval(v,lo,hi):
    if type(v) is not int or not lo<=v<=hi:raise ValueError("Invalid monitoring interval")
    return v
def questions(v):
    if not isinstance(v,list) or not v or any(not isinstance(x,str) or x not in QUESTIONS for x in v) or len(set(v))!=len(v):raise ValueError("Invalid status questions")
    return v
def provision(svc,chat,current,request,task,items,poll,idle,checks,guidance,*,expected_url=None):
    # Receive the caller's actual locator as evidence, not as a verified
    # browser binding or permission. Reuse the canonical link if present.
    from ..bridge_transcript import conversation_identity
    transcript=BridgeTranscript(svc.store)
    identity=transcript.identity_status(chat)
    saved=identity["conversation_url"]
    prior=current.get("simple_received_worker_url")
    received=saved or expected_url or identity.get("candidate_url")
    if expected_url is not None:
        incoming=conversation_identity(expected_url)
        other=transcript.local(expected_url)
        if other and other!=chat:raise Conflict("Worker URL belongs to another local chat")
        if transcript.connection(chat)["transport"]!="mcp":raise Conflict("Use the existing MCP worker conversation")
        if identity["report_status"]=="conflict" or any(conversation_identity(v)!=incoming for v in
                (saved,prior,identity.get("candidate_url")) if v):
            raise Conflict("Worker identity differs from recorded locator")
    if current.get("revision") and current.get("state") not in ("done","cancelled","deleted"):
        if not is_simple(current) or (task and task!=current["task_id"]) or (request and request!=current["request_message_id"]):raise Conflict("Another objective owns this supervisor")
        if received and not prior:
            if current.get("pending_feedback"):raise Conflict("Reconcile uncertain feedback first")
            return svc._save(current,simple_received_worker_url=received)
        return current
    if current.get("pending_feedback"):raise Conflict("Reconcile uncertain feedback first")
    if not request:raise ValueError("Choose original request")
    with svc.store.connect() as db:
        msg=db.execute("SELECT text,created FROM bridge_messages WHERE chat_id=? AND id=? AND speaker='user'",(chat,request)).fetchone()
    if not msg:raise ValueError("Original request not found")
    if current.get("revision") and msg[1]<=current["request_created"]:raise Conflict("New objective requires new request")
    items=items or [msg[0]]
    if not isinstance(items,list) or not 1<=len(items)<=40 or any(not isinstance(v,str) or not v.strip() or len(v)>16000 for v in items):raise ValueError("Invalid deliverables")
    if not isinstance(guidance,str) or len(guidance)>900:raise ValueError("Invalid guidance")
    interval(15 if poll is None else poll,5,300)
    interval(120 if idle is None else idle,10,3600)
    questions(list(QUESTIONS) if checks is None else checks)
    if not task:
        matches=[t["id"] for t in svc.tasks(chat) if t.get("goal")==msg[0]]
        if len(matches)>1:raise ValueError("Choose the existing objective task; multiple matching anchors")
        if matches:task=matches[0]
        else:
            from ..conversations import Conversations
            task=Conversations(svc.store).register_supervision_anchor(chat,request)
    bound(svc.store,chat,task)
    saved=svc.plans.read_current(task)
    plan=saved[0] if saved else None
    if plan and plan.goal!=msg[0]:raise Conflict("Plan differs from request")
    deliverables=[dict(id="deliverable-"+str(i),text=v.strip()) for i,v in enumerate(items,1)]
    if plan:
        for item in deliverables:
            matches=[step.id for step in plan.steps if step.objective.strip()==item["text"]]
            if len(matches)==1:item["step_id"]=matches[0]
    doc=dict(supervision_mode="simple",simple_goal=msg[0],deliverables=deliverables,
        enabled=True,state="monitoring",reason="objective_registered",request_message_id=request,request_created=msg[1],
        poll_interval_seconds=interval(15 if poll is None else poll,5,300),idle_seconds=interval(120 if idle is None else idle,10,3600),
        status_questions=questions(list(QUESTIONS) if checks is None else checks),simple_guidance=guidance,
        automatic_feedback=False,automatic_review=False,review_provider="local",handoff_mode="manual",
        max_no_progress=3,max_feedback=20,remind_index=False,remind_checkpoint=False,total_feedback=0,feedback_since_progress=0,
        last_activity_at=time.time(),pending_feedback=None,recommend_send=False,verified_steps=[],
        missing_criteria=[i["id"] for i in deliverables],simple_report=None,simple_report_history=[],simple_reply=None,
        simple_received_worker_url=received)
    return svc._register_document(chat,task,plan.version if plan else 1,current,doc)
def configure(s,settings):
    result=dict(settings)
    if result.get("automatic_review") is True:raise ValueError("Simple uses no model reviewer")
    if "poll_interval_seconds" in result:interval(result["poll_interval_seconds"],5,300)
    if "status_questions" in result:
        questions(result["status_questions"])
        if result["status_questions"]!=s.get("status_questions"):result["automatic_status_grant"]=None
    if "simple_guidance" in result and (not isinstance(result["simple_guidance"],str) or len(result["simple_guidance"])>900):raise ValueError("Invalid guidance")
    return result
def contract(s):
    return {"schema_version":1,"mission_id":s["task_id"],"plan_version":s["plan_version"],"local_chat_id":s["chat_id"],"original_request_id":s["request_message_id"],"supervisor_id":hashlib.sha256((s["chat_id"]+":"+s["task_id"]).encode()).hexdigest()[:32],"status_values":list(STATUSES),"deliverables":s["deliverables"],
        "example":{"mission_status":{"schema_version":1,"mission_id":s["task_id"],"plan_version":s["plan_version"],"status":"in_progress","completed":[],"remaining":[i["id"] for i in s["deliverables"]],"blockers":[],"evidence_action_ids":[]}},
        "instruction":"Reply normally; append one final JSON mission_status object after a work unit, completion or blocker. Report actual work only."}
def parse(text,s):
    if not isinstance(text,str) or len(text)>250000:return None
    raw=text.strip()
    if not raw.startswith("{"):
        match=re.search(r"(?:^|\n)\x60\x60\x60json[ \t]*\r?\n([^\x60]+)\r?\n\x60\x60\x60[ \t]*$",raw,re.I)
        if not match:return None
        raw=match.group(1)
    if len(raw)>24000:return None
    try:
        def pairs(items):
            result={}
            for k,v in items:
                if k in result:raise ValueError("Duplicate JSON key")
                result[k]=v
            return result
        outer=json.loads(raw,object_pairs_hook=pairs)
        if not isinstance(outer,dict) or set(outer)!={"mission_status"}:return None
        r=outer["mission_status"]
        if not isinstance(r,dict) or set(r)!={"schema_version","mission_id","plan_version","status","completed","remaining","blockers","evidence_action_ids"}:return None
        if type(r["schema_version"]) is not int or r["schema_version"]!=1 or type(r["plan_version"]) is not int or r["plan_version"]!=s["plan_version"] or r["mission_id"]!=s["task_id"] or r["status"] not in STATUSES:return None
        for k in ("completed","remaining","blockers","evidence_action_ids"):
            v=r[k]
            if not isinstance(v,list) or len(v)>80 or any(not isinstance(x,str) or not x.strip() or len(x)>1000 for x in v) or len(set(v))!=len(v):return None
        ids={i["id"] for i in s["deliverables"]}
        if set(r["completed"])&set(r["remaining"]) or not set(r["completed"]+r["remaining"])<=ids:return None
        return r
    except (ValueError,TypeError,KeyError,RecursionError):return None


def delivery_for(svc,s,receipt):
    transcript=BridgeTranscript(svc.store)
    url=transcript.remote(s["chat_id"])
    if not url or transcript.local(url)!=s["chat_id"]:return None
    identity=svc.status_request_identity(s,url)
    session=transcript.session(s["chat_id"]) or {}
    return next((d for d in reversed(session.get("simple_deliveries",[]))
        if d.get("receipt")==receipt and d.get("objective")==identity),None)

def arithmetic_evidence(s,text,report):
    # Verify only explicit, bounded integer multiplication answers in an
    # independently observed, correlated browser reply. No eval or model.
    results=[]
    for item in s["deliverables"]:
        if item["id"] not in report["completed"]:continue
        expr=re.fullmatch(r"(?:calculate\s+|חשב\s+)?(\d{1,9})\s*(?:\*|×|x|כפול)\s*(\d{1,9})\s*[.?]?",item["text"],re.I)
        if not expr:continue
        a,b=map(int,expr.groups())
        answers=re.findall(r"(?<!\d)"+str(a)+r"\s*(?:\*|×|x|כפול)\s*"+str(b)+r"\s*=\s*(\d{1,18})(?![\d.,])",text,re.I)
        if answers and all(int(v)==a*b for v in answers):
            results.append(item["id"])
    return results

def ingest(svc,s,text,source,reply_id,parent_id,anchored=False,sequence=None,code_blocks=None):
    if not is_simple(s) or not s.get("enabled"):return s
    identity=dict(source=source,reply_id=reply_id,parent_id=parent_id,sha256=digest(text))
    last=s.get("simple_reply") or {}
    if all(last.get(k)==v for k,v in identity.items()):return s
    if source=="mcp" and last.get("source")==source and sequence is not None and (last.get("sequence") or 0)>=sequence:return s
    report=parse(text,s)
    if report is None and isinstance(code_blocks,list) and len(code_blocks)==1 and isinstance(code_blocks[0],str):
        block=code_blocks[0].strip()
        if block and text.rstrip().endswith(block):
            report=parse(re.sub(r"^JSON\s*\n","",block,flags=re.I),s)
    previous=s.get("simple_report") or {}
    stamp=time.time()
    changes={"simple_reply":{**identity,"sequence":sequence,"observed_at":stamp,"status":"unassociated" if not anchored else "structured" if report else "prose"}}
    if report and not anchored:
        changes["simple_unassociated_report"]={**identity,"report":report,"reason":"parent_not_correlated"}
    if report and anchored:
        history=s.get("simple_report_history") or []
        duplicate=any(e.get("source")==source and e.get("reply_id")==reply_id for e in history)
        same_report=previous.get("report")==report
        correlated=bool(delivery_for(svc,s,parent_id))
        if duplicate:
            return s
        if previous and ((previous.get("source")!=source and not same_report and not correlated) or (previous.get("reply_id")==reply_id and previous.get("sha256")!=identity["sha256"])):
            changes["simple_unassociated_report"]={**identity,"report":report,"reason":"turn_order_unknown"}
        elif same_report and previous.get("source")=="browser" and source=="mcp":
            return s
        else:
            entry={**identity,"report":report,"observed_at":stamp,"sequence":sequence,"basis":svc.worker_report_basis(s),
                "verified_deliverables":arithmetic_evidence(s,text,report) if source=="browser" else []}
            changes.update(simple_report=entry,simple_report_history=(list(s.get("simple_report_history") or [])+[entry])[-50:])
            if any((previous.get("report") or {}).get(k)!=report.get(k) for k in ("completed","remaining","evidence_action_ids")):changes["simple_last_progress_at"]=stamp
    return svc._save(s,**changes)
def ingest_mcp(svc,chat,message_id,parent_message_id):
    s=svc.read(chat)
    if not is_simple(s) or not s.get("enabled"):return s
    with svc.store.connect() as db:
        row=db.execute("SELECT rowid AS seq,* FROM bridge_messages WHERE chat_id=? AND dedupe_key=? AND speaker='chatgpt'",(chat,chat+":mcp-message:"+message_id)).fetchone()
        if not row:return s
        parent=db.execute("SELECT id,dedupe_key,text FROM bridge_messages WHERE chat_id=? AND speaker='user' AND rowid<? ORDER BY rowid DESC LIMIT 1",(chat,row["seq"])).fetchone()
        latest=db.execute("SELECT MAX(rowid) FROM bridge_messages WHERE chat_id=? AND speaker IN ('user','chatgpt')",(chat,)).fetchone()
    if row["created"]<s["request_created"] or row["seq"]!=latest[0]:return s
    parent_matches=bool(parent and parent_message_id and parent_message_id in (parent["id"],(parent["dedupe_key"] or "").removeprefix(chat+":mcp-message:")))
    anchored=bool(parent_matches and parent["id"]==s["request_message_id"])
    if not anchored and parent_message_id:
        # A later MCP turn must identify an actual recorded delivery, not just
        # repeat the mission ID or claim to be a continuation.
        receipt=svc.status_request_receipt(s)
        delivery=delivery_for(svc,s,receipt)
        anchored=bool(delivery and ((parent_message_id==receipt and parent and parent["id"]==s["request_message_id"])
            or (parent_matches and parent["text"]==delivery.get("text"))))
    return ingest(svc,s,row["text"],"mcp",message_id,parent_message_id,anchored,row["seq"])

def _known_folder(name):
    """Resolve only explicit known-folder aliases, not arbitrary locations."""
    if os.name!="nt":
        from pathlib import Path
        return str(Path.home()/name)
    try:
        import ctypes
        import uuid
        folder_ids={"Desktop":"b4bfcc3a-db2c-424c-b029-7fe99a87c641",
                    "Documents":"fdd39ad0-238f-46af-adb4-6c85480369c7"}
        guid=(ctypes.c_ubyte*16).from_buffer_copy(uuid.UUID(folder_ids[name]).bytes_le)
        pointer=ctypes.c_wchar_p()
        fn=ctypes.windll.shell32.SHGetKnownFolderPath
        fn.argtypes=[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_void_p,ctypes.POINTER(ctypes.c_wchar_p)]
        fn.restype=ctypes.c_long
        try:
            if fn(ctypes.byref(guid),0,None,ctypes.byref(pointer))!=0:return None
            return pointer.value
        finally:
            if pointer:ctypes.windll.ole32.CoTaskMemFree(ctypes.cast(pointer,ctypes.c_void_p))
    except (OSError,AttributeError,ValueError,KeyError):return None


def _exact_path(value):
    if not isinstance(value,str) or not value or "\x00" in value:return None
    parts=re.split(r"[\\/]",value)
    if any(p in (".","..") for p in parts):return None
    if parts[0] in ("Desktop","Documents") and len(parts)>1:
        if any(not p or ":" in p for p in parts[1:]):return None
        base=_known_folder(parts[0])
        if not base:return None
        value=os.path.join(base,*parts[1:])
    if not os.path.isabs(value):return None
    return os.path.normcase(os.path.normpath(value))


def _file_predicate(text):
    """Explicit bounded grammar only; arbitrary prose is never a verifier."""
    prefix=r"(?:[A-Za-z0-9_-]{1,32}: )?(.+?) exists and "
    suffix=r"; independently read from disk\.?"
    exact=re.fullmatch(prefix+r"exact text is (.+)"+suffix,text)
    if exact:
        path=_exact_path(exact[1])
        return (path,"text",exact[2]) if path else None
    fields=re.fullmatch(prefix+r"parses as JSON with (.+)"+suffix,text)
    if fields:
        path=_exact_path(fields[1]); expected={}
        for pair in fields[2].split(" and "):
            match=re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]{0,63})=([A-Za-z0-9_.-]{1,256})",pair)
            if not match or match[1] in expected:return None
            expected[match[1]]=match[2]
        if path and expected:return path,"json",expected
    return None


def _readback_matches(action,predicate):
    if action.get("tool")!="read_file":return False
    path,kind,expected=predicate
    result=action.get("result") or {}
    args=action.get("args") or action.get("arguments") or {}
    if _exact_path(args.get("path"))!=path or _exact_path(result.get("path"))!=path:return False
    content=result.get("content")
    if (not isinstance(content,str) or result.get("offset")!=0 or
            "next_offset" not in result or result["next_offset"] is not None or
            result.get("total_characters")!=len(content) or
            result.get("sha256")!=hashlib.sha256(content.encode("utf-8")).hexdigest()):
        return False
    if kind=="text":return content==expected
    def unique(items):
        data={}
        for key,value in items:
            if key in data:raise ValueError("Duplicate JSON key")
            data[key]=value
        return data
    try:obj=json.loads(content,object_pairs_hook=unique)
    except (ValueError,TypeError,RecursionError):return False
    return isinstance(obj,dict) and all(obj.get(k)==v for k,v in expected.items())


def local_readback_evidence(svc,s,report,tasks,action_ids):
    """Only approved exact readbacks already recorded in this objective."""
    reported=set(report.get("evidence_action_ids",[])) & action_ids
    if not reported:return {}
    records=[action for _,action,_ in svc.reviewed_actions(tasks) if action["id"] in reported]
    verified={};used=set()
    for item in s["deliverables"]:
        if item["id"] not in report.get("completed",[]):continue
        predicate=_file_predicate(item["text"])
        if not predicate:continue
        matches=[a for a in records if a["id"] not in used and _readback_matches(a,predicate)]
        if matches:
            action=matches[-1];verified[item["id"]]=action["id"];used.add(action["id"])
    return verified


def projection(svc,s):
    report=(s.get("simple_report") or {}).get("report") or {}
    completed=set(report.get("completed",[]));remaining=set(report.get("remaining",[]))
    tasks=svc.tasks(s["chat_id"])
    anchor_tasks=[t for t in tasks if t["id"]==s["task_id"]]
    actions=svc.recent_objective_actions(s,tasks)
    # Explicit historical evidence must not age out with recent activity.
    reported_actions=svc.reported_objective_actions(s,report.get("evidence_action_ids",[]),
                                                   (s.get("simple_report") or {}).get("observed_at"))
    action_ids={a["id"] for a in reported_actions if a["state"]=="complete" and isinstance(a.get("result"),dict) and not a["result"].get("error") and a["result"].get("exit_code",0)==0}
    evidence_task_ids={a["task_id"] for a in reported_actions}
    verified=set();plan_verified=False
    saved=svc.plans.read_current(s["task_id"])
    if saved and saved[0].version==s["plan_version"] and saved[0].goal==s["simple_goal"]:
        from .supervisor_service import utc
        from .verifier import verify_plan
        plan=saved[0];now=utc(time.time())
        result=verify_plan(plan,svc.evidence(s,plan,anchor_tasks,now),at=now)
        verified={sid for sid,ok in result.steps if ok};plan_verified=result.completed
    browser_verified={v for entry in s.get("simple_report_history",[]) if entry.get("source")=="browser"
        for v in entry.get("verified_deliverables",[])}
    readbacks=local_readback_evidence(svc,s,report,[t for t in tasks if t["id"] in evidence_task_ids],action_ids) if not saved else {}
    items=[{**i,"reported":"completed" if i["id"] in completed else "remaining" if i["id"] in remaining else "omitted","verified":bool(i.get("step_id") in verified or i["id"] in browser_verified or i["id"] in readbacks)} for i in s["deliverables"]]
    conflict=report.get("status")=="mission_done" and (any(i["reported"]!="completed" for i in items) or bool(report.get("blockers")))
    signatures={}
    for a in actions:
        key=digest([a["tool"],a.get("arguments") or a.get("args") or {}])
        signatures.setdefault(key,[]).append(a["id"])
    repeated=[v for v in signatures.values() if len(v)>=3]
    return dict(goal=s["simple_goal"],deliverables=items,report=s.get("simple_report"),last_reply=s.get("simple_reply"),
        unassociated_report=s.get("simple_unassociated_report"),last_progress_at=s.get("simple_last_progress_at"),
        poll_interval_seconds=s["poll_interval_seconds"],idle_seconds=s["idle_seconds"],status_questions=s["status_questions"],guidance=s.get("simple_guidance",""),
        completion_conflict=conflict,goal_verified=bool((plan_verified or not saved) and items and all(i["verified"] and i["reported"]=="completed" for i in items) and report.get("status")=="mission_done" and not conflict),
        local_readback_evidence=readbacks,
        local_readback_proof=bool(items and len(readbacks)==len(items) and (s.get("simple_report") or {}).get("source")=="mcp"),
        reported_evidence_ids=[v for v in report.get("evidence_action_ids",[]) if v in action_ids],unmatched_evidence_ids=[v for v in report.get("evidence_action_ids",[]) if v not in action_ids],
        repeated_action_ids=repeated,scope_review_required=bool(repeated),status_receipt=svc.status_request_receipt(s),
        last_delivery=delivery_for(svc,s,svc.status_request_receipt(s)),
        delivery_response=(BridgeTranscript(svc.store).session(s["chat_id"]) or {}).get("last_status_advisory_response"),
        contract=contract(s))
def stage(svc,s):
    if not s.get("enabled"):return "verified" if s.get("state")=="done" else "inactive"
    tasks=svc.tasks(s["chat_id"])
    if any(t["state"] in ("queued","running","verifying") for t in tasks):return "working"
    if s.get("pending_feedback") or any(a["state"]=="pending" for t in tasks for a in svc.store.actions(t["id"])):return "blocked"
    if tasks and tasks[-1]["state"] in ("paused","waiting_user","waiting_desktop","waiting_review","failed","cancelled"):return "blocked"
    boundary=svc.worker_execution_boundary(s)
    if boundary:return boundary
    report=(s.get("simple_report") or {}).get("report") or {}
    if report.get("status") in ("blocked","needs_input","uncertain"):return "blocked"
    if (s.get("simple_report") or {}).get("basis")==svc.worker_report_basis(s):
        if report.get("status")=="mission_done":return "observe"
    last=s.get("simple_reply") or {}
    if last.get("status")=="structured" and not report.get("remaining") and (s.get("simple_report") or {}).get("reply_id")==last.get("reply_id") and (s.get("simple_report") or {}).get("basis")==svc.worker_report_basis(s):return "observe"
    sample=svc.current_worker_activity(s) or {};worker=svc.worker_observation(s) or {}
    if sample.get("remote_state")!="idle" or worker.get("remote_state")!="idle" or worker.get("phase")!="report_observed" or sample.get("reply_id")!=worker.get("reply_id"):return "observe"
    if time.time()-float(sample.get("changed_at") or time.time())<s["idle_seconds"]:return "observe"
    session=BridgeTranscript(svc.store).session(s["chat_id"]) or {}
    if session.get("last_status_advisory_reply")==sample.get("reply_id"):return "observe"
    if worker.get("request_id")==svc.status_request_receipt(s):
        grant=svc.status_request_grant(s) or {}
        delivery=delivery_for(svc,s,worker.get("request_id")) or {}
        entry=s.get("simple_report") or {}
        # A first status-only answer can authorize the next bounded work turn
        # under the existing owner continuation grant. Subsequent work turns
        # require actual reported progress; never loop on an unchanged answer.
        if not (grant.get("continue_remaining") and delivery
                and report.get("status")=="in_progress" and report.get("remaining")
                and not report.get("blockers") and entry.get("source")=="browser"
                and entry.get("reply_id")==worker.get("reply_id")
                and entry.get("basis")==svc.worker_report_basis(s)
                and (not delivery.get("continue_remaining")
                     or set(report.get("completed",[]))>set(delivery.get("completed_before",[])))):
            return "observe"
    if svc.status_request_receipt(s) and not session.get("last_status_advisory_response"):return "awaiting_status"
    local=svc.local_activity(s,tasks,svc.recent_objective_actions(s,tasks)) or {}
    return "status_due" if local.get("idle_threshold_reached") else "observe"
def evaluate(svc,s,now=None):
    data=projection(svc,s);phase=stage(svc,s)
    changes=dict(verified_steps=[i["id"] for i in data["deliverables"] if i["verified"]],missing_criteria=[i["id"] for i in data["deliverables"] if not i["verified"]],recommend_send=False)
    worker=svc.worker_observation(s) or {}
    sample=svc.current_worker_activity(s) or {}
    browser_proof=bool(worker.get("phase")=="report_observed" and sample.get("remote_state")=="idle"
        and sample.get("reply_id")==worker.get("reply_id") and svc.worker_report_current(s,worker))
    # Exact reviewed local proof can conclude a local-only mission. A mission
    # requiring browser reporting retains its existing observation gate.
    local_proof=data["local_readback_proof"] and not svc.worker_report_required(s,worker)
    if data["goal_verified"] and (svc.plans.read_current(s["task_id"]) or browser_proof or local_proof) and (s.get("simple_report") or {}).get("basis")==svc.worker_report_basis(s) and phase not in ("working","blocked","awaiting_status"):
        changes.update(enabled=False,state="done",reason="original_goal_verified",completion_record=svc.completion_snapshot(s,svc.worker_observation(s),changes["verified_steps"]))
    else:changes.update(state="working" if phase=="working" else "waiting_user" if phase=="blocked" else "monitoring",reason="active_execution" if phase=="working" else "task_requires_attention" if phase=="blocked" else "simple_monitoring")
    return svc._save(s,**changes) if any(s.get(k)!=v for k,v in changes.items()) else s
def pull(svc,s,result):
    data=projection(svc,s)
    result.update(supervision_mode="simple",simple=data,reporting_stage=stage(svc,s),chat_activity=svc.activity_summary(s))
    if not s.get("enabled"):return result
    advisory=dict(classification="simple_status",goal_verified=False,mission_contract=data["contract"],status_questions=s["status_questions"],remaining_acceptance=[i["id"] for i in data["deliverables"] if i["reported"]!="completed"],status_only=True)
    aid=digest([s["chat_id"],s["task_id"],s["plan_version"],advisory]);receipt=s.get("mcp_advisory_receipt") or {}
    return {**result,"advisory":advisory,"advisory_id":aid,"acknowledged":receipt.get("advisory_id")==aid,"receipt":receipt if receipt.get("advisory_id")==aid else None}
def status_message(s,continue_remaining=False):
    from pathlib import Path
    catalog=json.loads((Path(__file__).resolve().parents[1]/"locales"/"en.json").read_text(encoding="utf-8"))
    topics=[catalog["supervision.workspace.simple_question_"+key] for key in s["status_questions"]]
    prompt=catalog["supervision.workspace.simple_continue_prompt"] if continue_remaining else catalog["supervision.workspace.simple_status_prompt"]
    return (prompt+"\n"+"\n".join(topics)
        +"\n"+json.dumps({"deliverables":s["deliverables"],"current_report":(s.get("simple_report") or {}).get("report"),"report_example":contract(s)["example"]},ensure_ascii=False))
