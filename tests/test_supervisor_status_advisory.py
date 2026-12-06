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
