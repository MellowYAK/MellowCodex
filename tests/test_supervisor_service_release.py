"""Runtime integration on isolated real SQLite; fake external browser only."""
import asyncio
import json
import time
from types import SimpleNamespace
import pytest

from hub.agent_runtime_v2.supervisor_service import Supervisor, packet
from hub.bridge_transcript import BridgeTranscript
from hub.conversations import Conversations
from hub.store import Store, Conflict

URL="https://chatgpt.com/c/supervisor-test"
GOAL="Complete the explicitly authorized two-step fixture"

def setup(tmp_path,automatic=False,start_supervisor=True):
    store=Store(tmp_path/"supervision.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project)["id"]
    log=BridgeTranscript(store)
    log.configure(chat,"mcp",url=URL)
    log.append(chat,"user","user_to_chatgpt",GOAL,key="original")
    request=log.list(chat)[0]["id"]
    anchor=chats.submit(chat,"First fixture effect","inspect","fixture-anchor-1")
    criterion=lambda id,value:dict(id=id,description=id,verifier_type="custom",
        expected={"tool":"read_file","result_equals":{"content":value}})
    plan=dict(task_id=anchor["id"],version=1,goal=GOAL,
        constraints=["Do not execute unrelated work"],
        steps=[
            dict(id="step1",plan_version=1,objective="First effect",acceptance=[criterion("first","A")]),
            dict(id="step2",plan_version=1,objective="Second effect",dependencies=["step1"],acceptance=[criterion("second","B")])
        ],completion_criteria=[criterion("final","B")])
    svc=Supervisor(store)
    state=svc.start(chat,plan,request,automatic_feedback=automatic) if start_supervisor else None
    return store,chats,chat,log,svc,anchor,plan,state,request

def reviewed(store,task,value,approved=True):
    action=store.begin_action(task["id"],"read_file",{"path":"fixture"})
    store.end_action(action,{"content":value})
    store.event(task["id"],"verification",{"checks":[{"passed":True}],"attempt_action_ids":[action]})
    store.update(task["id"],state="done",result="fixture result")
    if approved:store.event(task["id"],"review_decision",{"decision":"approve"})

def remote(plan,reply_id="reply-1",user_id="human-1",text=None,goal=GOAL,**extra):
    if text is None:text=json.dumps({"supervisor_status":{"task_id":plan["task_id"],"plan_version":1,"status":"ready_for_continuation"}})
    return {"url":URL,"composer":True,"generating":False,"draft":"","bound_verified":True,
        "user_messages":[{"id":user_id,"text":goal}],
        "replies":[{"id":reply_id,"user_id":user_id,"text":text}],**extra}

def test_actual_store_completion_and_reopen(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    s=svc.evaluate(chat)
    assert s["verified_steps"]==["step1"] and s["enabled"]
    assert Supervisor(Store(store.path)).read(chat)["verified_steps"]==["step1"]
    second=chats.submit(chat,"Second fixture effect","inspect","fixture-anchor-2")
    reviewed(store,second,"B",approved=False)
    assert svc.evaluate(chat)["verified_steps"]==["step1"]
    store.event(second["id"],"review_decision",{"decision":"approve"})
    done=svc.evaluate(chat)
    assert done["state"]=="done" and not done["enabled"]
    assert done["verified_steps"]==["step1","step2"]
    with pytest.raises(Conflict):svc.configure(chat,done["revision"],enabled=True)
    assert svc.start(chat,plan,request)["state"]=="done"

def test_feedback_receipt_restart_and_duplicate_prevention(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    start=time.time()
    page=remote(plan)
    first=svc.evaluate(chat,page,now=start)
    assert not first["recommend_send"]
    ready=svc.evaluate(chat,page,now=start+31)
    assert ready["recommend_send"]
    reserved=svc.reserve_feedback(ready,"reply-1")
    assert "step2" in reserved["pending_feedback"]["message"]
    with pytest.raises(Conflict):svc.reserve_feedback(ready,"reply-1")
    reopened=Supervisor(Store(store.path))
    assert reopened.read(chat)["pending_feedback"]
    assert not reopened.evaluate(chat,page,now=start+32)["recommend_send"]
    reopened.delivery(chat,receipt={"sent":True,"pending":{"user_id":"feedback-1"}})
    assert not reopened.evaluate(chat,page,now=start+100)["recommend_send"]
    next_page=remote(plan,"reply-2","feedback-1",goal="feedback message")
    reopened.evaluate(chat,next_page,now=start+101)
    assert reopened.evaluate(chat,next_page,now=start+132)["recommend_send"]
    paused=reopened.configure(chat,reopened.read(chat)["revision"],enabled=False)
    assert paused["state"]=="paused" and not paused["enabled"]

@pytest.mark.parametrize("override",[
    {"text":"I cannot proceed without authorization."},
    {"goal":"A new, unrelated user request"},
    {"bound_verified":False},
    {"generating":True},
    {"draft":"human draft"},
    {"url":"https://chatgpt.com/c/another"},
    {"overlay":True},
    {"rate_limited":True},
    {"approval_required":True},
    {"policy_blocked":True},
    {"user_paused":True},
])
def test_no_automatic_feedback_on_unsafe_or_unbound_turn(tmp_path,override):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    now=time.time()
    page=remote(plan,**override)
    svc.evaluate(chat,page,now=now)
    assert not svc.evaluate(chat,page,now=now+35)["recommend_send"]

def test_unknown_delivery_never_replayed(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    now=time.time()
    svc.evaluate(chat,remote(plan),now=now)
    ready=svc.evaluate(chat,remote(plan),now=now+31)
    svc.reserve_feedback(ready,"reply-1")
    failed=svc.delivery(chat,error=RuntimeError("receipt absent"))
    assert not failed["enabled"] and failed["pending_feedback"]
    with pytest.raises(Conflict):svc.configure(chat,failed["revision"],enabled=True)

def test_ui_and_mcp_share_same_state(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc,transcript=log),raising=False)
    async def local(path,data=None,**kw):
        assert path.startswith("/api/chats/"+chat+"/supervision")
        if path.endswith("/settings"):
            return await module.execution_supervision_settings(chat,module.ExecutionSupervisionSettings(**data))
        return await module.execution_supervision_status(chat)
    monkeypatch.setattr(gateway,"local",local)
    view=asyncio.run(gateway.execution_supervisor_status(chat))
    assert view["plan"]["goal"]==GOAL and view["requests"][0]["id"]==request
    changed=asyncio.run(gateway.execution_supervisor_configure(chat,view["state"]["revision"],idle_seconds=60,enabled=False))
    assert changed["state"]["idle_seconds"]==60
    assert asyncio.run(module.execution_supervision_status(chat))["state"]["state"]=="paused"
    assert "supervision.js" in (module.STATIC/"index.html").read_text(encoding="utf-8")

def test_feedback_opt_in_needs_real_url_and_packet_is_strict(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    assert not packet(json.dumps({"supervisor_status":{"task_id":plan["task_id"],"plan_version":True,"status":"ready_for_continuation"}}),plan["task_id"],1)
    assert not packet("I cannot do this. "+remote(plan)["replies"][0]["text"],plan["task_id"],1)
    assert svc.read(chat)["automatic_feedback"] is False

def test_busy_boundary_clears_after_actual_review(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    assert svc.evaluate(chat)["reason"]=="active_execution"
    reviewed(store,anchor,"A")
    assert svc.evaluate(chat)["reason"]=="work_boundary_clear"
    now=time.time()
    page=remote(plan)
    svc.evaluate(chat,page,now=now)
    assert svc.evaluate(chat,page,now=now+31)["recommend_send"]

def test_existing_browser_lane_dispatches_once(tmp_path):
    from hub.bridge_controller import BridgeController
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    state=svc.enable_autonomous_handoff(chat,s["revision"])
    assert state["handoff_mode"]=="autonomous"
    reviewed(store,anchor,"A")
    page=remote(plan)
    svc.evaluate(chat,page,now=time.time()-40)
    sent=[]
    class FixtureBridge:
        bound_url=URL
        async def read(self):
            return dict(page)
        async def send(self,text,expected_turn=None,authorize=None):
            assert authorize() and expected_turn==(URL,"human-1","reply-1")
            sent.append(text)
            return {"sent":True,"pending":{"user_id":"fixture-receipt"}}
    controller=BridgeController.__new__(BridgeController)
    controller.engine=SimpleNamespace(store=store,lock=asyncio.Lock(),jobs={})
    controller.supervisor=svc
    controller.transcript=log
    controller.bridge=FixtureBridge()
    controller.state={"chat_id":chat,"enabled":False}
    controller.save=lambda:None
    controller._supervisor_open_attempts={}
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert len(sent)==1 and svc.read(chat)["last_feedback_receipt"]=="fixture-receipt"
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert len(sent)==1

def test_play_recovery_does_not_replay_supervisor_draft():
    from hub.bridge_controller import BridgeController
    controller=BridgeController.__new__(BridgeController)
    controller.state={"supervisor_feedback":True,"continuous":True,
                      "pending_outbound_text":"previous supervisor message"}
    assert asyncio.run(controller.reconcile_submission()) is False

def test_review_context_survives_separate_mcp_tasks(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    for i in range(6):
        task=chats.submit(chat,"Repeated read","inspect","repeat-"+str(i))
        reviewed(store,task,"A")
    current=svc.evaluate(chat)
    context=current["review_context"]
    assert context["ready_steps"][0]["id"]=="step2"
    assert context["repeated_read_evidence"]
    assert len(context["recent_actions"])==7
    assert not current.get("recommend_send")

def test_incomplete_plain_reply_produces_advice_not_automatic_send(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    page=remote(plan,text="First step finished. Second step not completed.")
    result=svc.evaluate(chat,page)
    assert result["reason"]=="no_authorized_continuation_signal"
    assert "not verified complete" in result["guidance"]
    assert not result["recommend_send"]


def test_feedback_packet_uses_verified_evidence_and_fixed_objective(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    review=svc.feedback_review_packet(chat)
    assert review["supervisor_revision"]==state["revision"]
    assert review["goal_verified"] is False
    context=review["review_context"]
    assert context["original_goal"]==GOAL
    assert context["objective_identity"]=={"task_id":anchor["id"],"plan_version":1}
    assert context["verified_evidence"][0]["criterion_id"]=="first"
    assert context["ready_steps"][0]["id"]=="step2"
    page=remote(plan,text="First step finished. Second step not completed.")
    result=svc.evaluate(chat,page)
    assert result["review_context"]["reply_review"]["classification"]=="unverified_reply_requires_review"
    assert not result["recommend_send"]
    svc.configure(chat,result["revision"],enabled=False)
    assert svc.feedback_review_packet(chat) is None


def test_mirrored_mcp_reply_is_advisory_without_browser_permission(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    log.append(chat,"chatgpt","chatgpt_to_agent","First step finished. Second step remains.",key="reply")
    result=svc.evaluate(chat)
    assert result["review_context"]["reply_review"]["source"]=="mirrored_mcp_correspondence"
    assert result["review_context"]["reply_review"]["automatic_send_eligible"] is False
    assert not result.get("recommend_send") and result["enabled"]
    assert "remains open" in result["guidance"]
    log.append(chat,"user","user_to_chatgpt","Different request",key="new-goal")
    assert "reply_review" not in svc.evaluate(chat)["review_context"]


def test_director_review_packet_rejects_unrelated_task(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path)
    other=chats.create(chats.get(chat)["project_id"])["id"]
    unrelated=chats.submit(other,"Other conversation","inspect","unrelated")
    with pytest.raises((Conflict,ValueError,KeyError)):
        svc.feedback_review_packet(chat,unrelated["id"])


def test_existing_consultation_receives_context_and_fences_stale_advice():
    from hub.chatgpt_bridge import ChatGPTBridge
    bridge=ChatGPTBridge.__new__(ChatGPTBridge)
    current=[True];sent=[]
    bridge.on_supervisor_consultation=lambda:{"url":URL,"packet":{"supervisor_revision":7,"review_context":{"missing_criteria":["second"]}},"authorize":lambda:current[0]}
    async def read():return {"url":URL,"composer":True,"user_messages":[{"id":"u"}],"replies":[{"id":"r","user_id":"u"}]}
    async def send(text,**kwargs):
        assert kwargs["expected_turn"]==(URL,"u","r") and kwargs["authorize"]()
        sent.append(text)
    async def wait(timeout):
        current[0]=False
        return {"text":"Old recommendation"}
    bridge.read=read;bridge.send=send;bridge.wait_reply=wait
    result=asyncio.run(bridge.ask("Review the current step"))
    assert len(sent)==1 and "second" in sent[0]
    assert result["supervisor_advisory_current"] is False
    assert "Old recommendation" not in result["text"]


def test_mcp_registers_assistant_proposed_plan_from_mirrored_request(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,start_supervisor=False)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc,transcript=log),raising=False)
    async def local(path,data=None,**kw):
        if path.endswith("/start"):
            return await module.execution_supervision_start(chat,module.ExecutionSupervisionStart(**data))
        return await module.execution_supervision_status(chat)
    monkeypatch.setattr(gateway,"local",local)
    initial=asyncio.run(gateway.execution_supervisor_status(chat))
    assert initial["requests"][0]["text"]==GOAL and initial["plan"] is None
    result=asyncio.run(gateway.execution_supervisor_start(chat,request,plan))
    assert result["plan"]["goal"]==GOAL and result["state"]["enabled"]
    assert svc.plans.read_current(anchor["id"])[0].goal==GOAL


def test_final_evidence_id_cannot_alias_last_step(tmp_path):
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,start_supervisor=False)
    plan["completion_criteria"][0]["id"]="second"
    with pytest.raises(ValueError,match="Final criterion IDs"):
        svc.start(chat,plan,request)
