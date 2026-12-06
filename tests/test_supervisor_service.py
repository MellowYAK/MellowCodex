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

def setup(tmp_path,automatic=False):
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
    state=svc.start(chat,plan,request,automatic_feedback=automatic)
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


def test_chatgpt_independent_review_exchange(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    from hub.agent_runtime_v2.supervisor_chatgpt import import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(
        transcript=log,supervisor=svc),raising=False)

    async def local(path,data=None,**kwargs):
        if path.endswith("/provider"):
            return await module.execution_supervision_provider(chat,module.SupervisorProviderSettings(**data))
        if path.endswith("/external-preview"):
            return await module.execution_supervision_external_preview(chat,module.ExecutionSupervisionReview(**data))
        if path.endswith("/external-import"):
            return await module.execution_supervision_external_import(chat,module.SupervisorExternalReply(**data))
        if path.endswith("/supervision"):
            return await module.execution_supervision_status(chat)
        raise AssertionError(path)

    monkeypatch.setattr(gateway,"local",local)

    async def check():
        view=await gateway.execution_supervisor_provider(chat,state["revision"],"chatgpt","Focus on incomplete work")
        assert view["state"]["review_provider"]=="chatgpt"
        assert view["state"]["automatic_review"] is False
        assert not view["state"]["automatic_feedback"]
        assert Supervisor(Store(store.path)).read(chat)["review_provider"]=="chatgpt"
        with pytest.raises(ValueError):
            svc.configure(chat,view["state"]["revision"],automatic_review=True)
        preview=await gateway.execution_supervisor_external_preview(chat,view["state"]["revision"])
        assert not preview["remote_sent"] and preview["advisory_only"]
        assert "Focus on incomplete work" in preview["prompt"]
        assert "Review evidence:" in preview["prompt"]
        assert svc.read(chat)["verified_steps"]==["step1"]
        same=await gateway.execution_supervisor_external_preview(chat,preview["revision"])
        assert same["review_id"]==preview["review_id"]
        reply=json.dumps({"review_id":preview["review_id"],
            "context_digest":preview["context_digest"],
            "review":{"classification":"incomplete","explanation":"The second effect is missing.",
                      "next_step_id":"step2","evidence_action_ids":["not-a-recorded-action"]}})
        with pytest.raises(ValueError):
            import_exchange(svc,chat,same["revision"],reply,False)
        result=await gateway.execution_supervisor_external_import(chat,same["revision"],reply,True)
        assert result["current"] and result["advisory_only"] and not result["remote_sent"]
        assert result["review"]["provider"]=="chatgpt"
        assert result["review"]["source"]=="user_supplied_external_review"
        assert result["review"]["evidence_action_ids"]==[]
        assert result["review"]["next_step_id"]=="step2"
        persisted=await gateway.execution_supervisor_status(chat)
        assert persisted["semantic_review"]["current"]
        assert persisted["state"]["verified_steps"]==["step1"]
        assert persisted["state"]["enabled"]
        assert len(persisted["state"]["external_review_history"])==1
        assert persisted["state"]["external_review_pending"] is None
        with pytest.raises(Conflict):
            import_exchange(svc,chat,persisted["state"]["revision"],reply,True)
        paused=svc.configure(chat,persisted["state"]["revision"],enabled=False)
        with pytest.raises(Conflict):
            await gateway.execution_supervisor_external_preview(chat,paused["revision"])

    asyncio.run(check())


def test_chatgpt_external_review_stale_evidence_rejected(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import configure_provider,prepare_exchange,import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,chat,state["revision"])
    reply=json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],
        "review":{"classification":"incomplete","explanation":"Second step pending"}})
    log.append(chat,"user","user_to_chatgpt","New information in the same objective")
    state=svc.read(chat)
    with pytest.raises(Conflict):
        import_exchange(svc,chat,state["revision"],reply,True)
    assert not svc.read(chat).get("semantic_review")


def test_openai_advisory_api_review(tmp_path,monkeypatch):
    import hub.agent_runtime_v2.supervisor_chatgpt as external
    import httpx

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=external.configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=external.prepare_exchange(svc,chat,state["revision"])
    monkeypatch.setenv("OPENAI_API_KEY","fixture-only-not-a-real-key")
    requests=[]
    mode=["success"]

    class Client:
        def __init__(self,**kwargs):
            assert kwargs["follow_redirects"] is False
            assert kwargs["trust_env"] is False
        async def __aenter__(self):
            return self
        async def __aexit__(self,*args):
            return False
        async def post(self,url,**kwargs):
            assert url=="https://api.openai.com/v1/responses"
            assert kwargs["headers"]["Authorization"]=="Bearer fixture-only-not-a-real-key"
            payload=kwargs["json"]
            assert payload["tools"]==[] and payload["store"] is False
            assert payload["text"]["format"]["strict"] is True
            assert payload["max_output_tokens"]==2048
            assert preview["prompt"] in payload["input"]
            requests.append(payload)
            content={"type":"output_text","text":json.dumps({
                "classification":"incomplete","explanation":"Second step remains",
                "next_step_id":"step2","evidence_action_ids":[]})}
            if mode[0]=="refusal":
                content={"type":"refusal","refusal":"declined"}
            return httpx.Response(200,json={"status":"completed","output":[
                {"type":"message","content":[content]}]})

    monkeypatch.setattr(httpx,"AsyncClient",Client)

    async def check():
        args=(svc,chat,preview["revision"],preview["review_id"],
              preview["context_digest"],"gpt-4.1-mini")
        with pytest.raises(ValueError):
            await external.run_api_review(*args,False)
        assert not requests
        mode[0]="refusal"
        with pytest.raises(Conflict):
            await external.request_openai_review(preview["prompt"],"gpt-4.1-mini","fixture-only-not-a-real-key")
        assert len(requests)==1
        mode[0]="success"
        result=await external.run_api_review(*args,True)
        assert result["review"]["source"]=="openai_api_review"
        assert result["advisory_only"] and result["remote_sent"]
        assert len(requests)==2
        saved=svc.read(chat)
        assert saved["external_api_attempt"]["status"]=="received"
        assert saved["verified_steps"]==["step1"] and saved["enabled"]
        assert not saved["automatic_feedback"]
        with pytest.raises(Conflict):
            await external.run_api_review(svc,chat,saved["revision"],preview["review_id"],
                preview["context_digest"],"gpt-4.1-mini",True)
        assert len(requests)==2

    asyncio.run(check())


def test_chatgpt_preview_observed_latest_reply_and_activity(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import configure_provider,prepare_exchange,import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    log.append(chat,"user","user_to_chatgpt","Continue the existing goal")
    log.append(chat,"chatgpt","chatgpt_to_agent","The first effect passed; second remains")
    state=svc.evaluate(chat)
    state=configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,chat,state["revision"])
    packet=json.loads(preview["prompt"].split("Review evidence: ",1)[1])
    assert packet["reply_review"]["excerpt"]=="The first effect passed; second remains"
    assert packet["reply_review"]["source"]=="mirrored_mcp_correspondence"
    assert packet["reply_review"]["automatic_send_eligible"] is False
    assert packet["local_activity"]["remote_generation"]=="unknown"
    assert "idle_threshold_reached" not in packet["local_activity"]
    assert "excerpt" in preview["disclosure_notice"]
    assert not preview["remote_sent"]
    reply=json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],
        "review":{"classification":"incomplete","explanation":"Second effect missing"}})
    log.append(chat,"user","user_to_chatgpt","A further user message")
    with pytest.raises(Conflict):
        import_exchange(svc,chat,svc.read(chat)["revision"],reply,True)
    newer=prepare_exchange(svc,chat,svc.read(chat)["revision"])
    newer_packet=json.loads(newer["prompt"].split("Review evidence: ",1)[1])
    assert not newer_packet.get("reply_review")
    assert newer["context_digest"]!=preview["context_digest"]
