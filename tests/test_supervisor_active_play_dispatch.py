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

def test_active_play_dispatches_once(tmp_path):
    from hub.bridge_controller import BridgeController
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    s=svc.enable_autonomous_handoff(chat,s["revision"])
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
    controller.state={"chat_id":chat,"enabled":True}
    controller.save=lambda:None
    controller._supervisor_open_attempts={}
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert len(sent)==1 and svc.read(chat)["last_feedback_receipt"]=="fixture-receipt"
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert len(sent)==1
