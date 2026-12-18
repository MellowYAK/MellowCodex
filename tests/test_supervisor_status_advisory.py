"""Explicit status-only delivery reuses exact browser send boundary."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
import pytest
from hub.bridge_controller import BridgeController
from hub.store import Conflict
from test_supervisor_service import setup

def fixture(tmp_path):
    store,chats,chat,log,svc,*_=setup(tmp_path,True)
    url=log.remote(chat);state=svc.read(chat)
    controller=BridgeController.__new__(BridgeController)
    controller.engine=SimpleNamespace(store=store,lock=asyncio.Lock(),jobs={})
    controller.supervisor=svc;controller.transcript=log
    controller.state={"enabled":False,"chat_id":chat}
    controller.save=Mock()
    page={"url":url,"composer":True,"user_messages":[{"id":"u"}],"replies":[{"id":"r","user_id":"u"}]}
    browser=SimpleNamespace(bound_url=url,pending=None,read=AsyncMock(return_value=page))
    async def send(text,**kw):
        assert kw["expected_turn"]==(url,"u","r") and kw["authorize"]()
        assert "Do not execute tools" in text and "ready_for_continuation" not in text
        return {"sent":True,"pending":{"user_id":"receipt-fixture"}}
    browser.send=AsyncMock(side_effect=send);controller.bridge=browser
    page["generating"]=False
    return controller,chat,url,state,browser,page

def test_status_only_receipt_and_no_repeat(tmp_path):
    c,chat,url,s,b,page=fixture(tmp_path)
    result=asyncio.run(c.send_status_advisory(chat,s["revision"],url))
    assert result["receipt"]=="receipt-fixture" and result["advisory_only"]
    assert result["automatic_continuation"] is False
    assert c.supervisor.read(chat)==s
    with pytest.raises(Conflict):asyncio.run(c.send_status_advisory(chat,s["revision"],url))
    b.send.assert_awaited_once()

@pytest.mark.parametrize("field,value",[("generating",True),("draft","human draft"),("policy_blocked",True),("approval_required",True),("url","https://chatgpt.com/c/other")])
def test_status_advisory_blocked_turn(tmp_path,field,value):
    c,chat,url,s,b,page=fixture(tmp_path)
    page[field]=value
    with pytest.raises(Conflict):asyncio.run(c.send_status_advisory(chat,s["revision"],url))
    b.send.assert_not_called()

def test_owner_confirmation(tmp_path,monkeypatch):
    import hub.app as module
    c,chat,url,s,b,page=fixture(tmp_path)
    monkeypatch.setattr(module.app.state,"bridge",c,raising=False)
    origin=next(iter(module.ALLOWED_ORIGINS))
    owner=SimpleNamespace(headers={"origin":origin},cookies={"hub_session":module.TOKEN})
    external=SimpleNamespace(headers={"origin":origin,"x-hub-key":"fixture"},cookies={"hub_session":module.TOKEN})
    body=module.SupervisorFeedbackBind(expected_revision=s["revision"],expected_url=url,user_confirmed=True)
    with pytest.raises(Conflict):asyncio.run(module.execution_supervision_status_advisory(chat,body,external))
    with pytest.raises(Conflict):asyncio.run(module.execution_supervision_status_advisory(chat,body.model_copy(update={"user_confirmed":False}),owner))
    b.send.assert_not_called()
    assert asyncio.run(module.execution_supervision_status_advisory(chat,body,owner))["sent"]

def test_status_response_is_collected_once_on_existing_receipt(tmp_path):
    from test_supervisor_service import reviewed
    c,chat,url,_,b,page=fixture(tmp_path)
    # Complete the original local effect, leaving the second criterion open.
    anchor=c.supervisor.tasks(chat)[0]
    reviewed(c.engine.store,anchor,"A")
    state=c.supervisor.evaluate(chat)
    c.save=lambda:c.transcript.save_session(c.state)
    b.tab_id="existing-bound-worker"
    async def tick():
        c._supervisor_poll_at=-100
        await c.supervisor_tick()
    async def exercise():
        result=await c.send_status_advisory(chat,state["revision"],url)
        receipt=result["receipt"]
        assert c.supervisor.status_request_receipt(c.supervisor.read(chat))==receipt
        b.pending={"url":url,"user_id":receipt}
        page.update(generating=True,user_messages=[{"id":receipt,"text":"Status request"}])
        await tick()
        assert b.pending["user_id"]==receipt
        assert c.supervisor.read(chat)["worker_observation"]["phase"]=="generating"
        page.update(generating=False,replies=[{"id":"report-1","user_id":receipt,
                    "text":"First effect verified. Second effect remains open."}])
        await tick()
        state2=c.supervisor.read(chat)
        observed=state2["worker_observation"]
        assert observed["report_kind"]=="status_response"
        assert observed["request_id"]==receipt and observed["reply_id"]=="report-1"
        assert b.pending is None
        assert c.state["last_status_advisory_response"]=="report-1"
        assert c.supervisor.feedback_review_packet(chat)["review_context"]["reply_review"]["reply_id"]=="report-1"
        assert c.supervisor.list_supervisors()[0]["worker_observation"]["phase"]=="report_observed"
        assert "excerpt" not in c.supervisor.list_supervisors()[0]["worker_observation"]
        before=len(c.transcript.list(chat))
        await tick()
        assert len(c.transcript.list(chat))==before
        with pytest.raises(Conflict,match="status response"):
            await c.send_status_advisory(chat,c.supervisor.read(chat)["revision"],url)
        b.send.assert_awaited_once()
        assert not c.supervisor.pull_advisory(chat)["continuation_authorized"]
    asyncio.run(exercise())


def test_status_advisory_unknown_generation_is_not_idle(tmp_path):
    c,chat,url,s,b,page=fixture(tmp_path)
    page.pop("generating")
    with pytest.raises(Conflict,match="clear idle boundary"):
        asyncio.run(c.send_status_advisory(chat,s["revision"],url))
    b.send.assert_not_called()



def test_automatic_status_requires_dedicated_owner_grant(tmp_path,monkeypatch):
    import hub.app as module
    c,chat,url,s,b,page=fixture(tmp_path)
    monkeypatch.setattr(module.app.state,'bridge',c,raising=False)
    origin=next(iter(module.ALLOWED_ORIGINS))
    owner=SimpleNamespace(headers={'origin':origin},cookies={'hub_session':module.TOKEN})
    external=SimpleNamespace(headers={'origin':origin,'x-hub-key':'fixture'},cookies={'hub_session':module.TOKEN})
    body=module.SupervisorStatusRequests(expected_revision=s['revision'],expected_url=url,user_confirmed=True,enabled=True)
    with pytest.raises(Conflict):asyncio.run(module.execution_supervision_status_requests(chat,body,external))
    with pytest.raises(Conflict):asyncio.run(module.execution_supervision_status_requests(chat,body.model_copy(update={'user_confirmed':False}),owner))
    result=asyncio.run(module.execution_supervision_status_requests(chat,body,owner))
    assert result['automatic_status_requests'] and not result['remote_sent'] and not result['continuation_authorized']
    b.send.assert_not_called()
    state=c.supervisor.read(chat);c.supervisor.configure(chat,state['revision'],enabled=False)
    state=c.supervisor.read(chat);c.supervisor.configure(chat,state['revision'],enabled=True,automatic_feedback=True)
    assert c.supervisor.status_request_grant(c.supervisor.read(chat)) is None


def test_automatic_status_due_sends_once_and_collects(tmp_path,monkeypatch):
    from test_supervisor_service import reviewed
    c,chat,url,_,b,page=fixture(tmp_path)
    svc=c.supervisor;reviewed(c.engine.store,svc.tasks(chat)[0],'A');state=svc.evaluate(chat)
    c.save=lambda:c.transcript.save_session(c.state);b.tab_id='existing-bound-worker'
    page['user_messages'][0]['text']=svc.plan(state).goal
    page['replies'][0]['text']=''
    monkeypatch.setattr(svc,'local_activity',lambda *a,**k:{'idle_threshold_reached':True})
    async def tick():
        c._supervisor_poll_at=-100
        await c.supervisor_tick()
    async def exercise():
        await tick();b.send.assert_not_called()
        state=svc.read(chat);svc.configure_status_requests(chat,state['revision'],url,True)
        page['generating']=True
        await tick();b.send.assert_not_called()
        page['generating']=False
        await tick();b.send.assert_awaited_once()
        state=svc.read(chat);assert state['automatic_status_grant']['used']==1
        await tick();b.send.assert_awaited_once()
        receipt=svc.status_request_receipt(svc.read(chat));assert receipt=='receipt-fixture'
        b.pending={'url':url,'user_id':receipt}
        page.update(user_messages=[{'id':receipt,'text':'Status request'}],replies=[{'id':'report-1','user_id':receipt,'text':'A done; B open.'}])
        await tick();assert b.pending is None
        assert svc.worker_observation(svc.read(chat))['report_kind']=='status_response'
        await tick();b.send.assert_awaited_once()
    asyncio.run(exercise())
