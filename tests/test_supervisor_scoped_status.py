import asyncio
from types import SimpleNamespace
import pytest
from test_supervisor_service import setup, reviewed, remote, URL, Conflict

def test_explicit_owner_status_and_no_periodic_send(tmp_path,monkeypatch):
    from hub.bridge_controller import BridgeController
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    page=remote(plan)
    sent=[]
    class FixtureBridge:
        bound_url=URL
        pending=None
        async def read(self):
            return dict(page)
        async def send(self,text,expected_turn=None,authorize=None):
            assert authorize() and expected_turn==(URL,"human-1","reply-1")
            assert "Do not execute tools" in text
            assert "ready_for_continuation" not in text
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
    assert not sent and not svc.read(chat).get("pending_feedback")
    # The authenticated local owner route, not an idle poll, initiates delivery.
    import hub.app as module
    monkeypatch.setattr(module.app.state,"bridge",controller,raising=False)
    owner=SimpleNamespace(headers={"origin":next(iter(module.ALLOWED_ORIGINS))},
                          cookies={"hub_session":module.TOKEN})
    svc.evaluate(chat)
    body=module.SupervisorFeedbackBind(expected_revision=svc.read(chat)["revision"],
                                        expected_url=URL,user_confirmed=True)
    # Neither the MCP transport nor an unconfirmed owner request may send.
    nonowner=SimpleNamespace(headers={"x-hub-key":"fixture-not-a-real-key"},cookies={})
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_status_advisory(chat,body,nonowner))
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_status_advisory(
            chat,body.model_copy(update={"user_confirmed":False}),owner))
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_status_advisory(
            chat,body.model_copy(update={"expected_url":"https://chatgpt.com/c/wrong"}),owner))
    assert not sent
    page["draft"]="fixture human draft"
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_status_advisory(chat,body,owner))
    page["draft"]=""
    assert not sent
    receipt=asyncio.run(module.execution_supervision_status_advisory(chat,body,owner))
    assert receipt["receipt"]=="fixture-receipt" and not receipt["automatic_continuation"]
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_status_advisory(chat,body,owner))
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert len(sent)==1

def test_scoped_mcp_status_requires_current_pair_and_exact_binding(tmp_path,monkeypatch):
    from hub.bridge_controller import BridgeController
    import hub.mcp_gateway as gateway
    from hub import owner_broker
    store,chats,chat,log,svc,anchor,plan,s,request=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    controller=BridgeController.__new__(BridgeController)
    controller.transcript=log; controller.supervisor=svc
    svc.evaluate(chat)
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda token:"a"*64)
    monkeypatch.setattr(gateway,"get_access_token",lambda:None)
    allowed=True
    verified=True
    calls=[]
    paired_chat=chat
    def match(chat_id,url,fingerprint):
        return {"broker_verified":verified,"consent_matches":allowed and url==URL
                and chat_id==paired_chat and fingerprint=="a"*64}
    monkeypatch.setattr(owner_broker,"feedback_consent_match",match)
    async def local(path,**kw):
        calls.append(path)
        return controller.scoped_status_advisory(chat,URL)
    monkeypatch.setattr(gateway,"local",local)
    result=asyncio.run(gateway.execution_supervisor_authorized_status(chat,URL))
    assert result["consent_matches"] and result["advisory_only"]
    assert result["advisory"] is not None and not result["remote_sent"]
    assert not result["continuation_authorized"]
    with pytest.raises(Conflict):
        controller.scoped_status_advisory(chat,"https://chatgpt.com/c/wrong")
    allowed=False
    result=asyncio.run(gateway.execution_supervisor_authorized_status(chat,URL))
    assert not result["consent_matches"] and result["advisory"] is None


    allowed=True
    verified=False
    result=asyncio.run(gateway.execution_supervisor_authorized_status(chat,URL))
    assert result["advisory"] is None and not result["consent_matches"]
    verified=True
    result=asyncio.run(gateway.execution_supervisor_authorized_status(chat,"https://chatgpt.com/c/wrong"))
    assert result["advisory"] is None and not result["consent_matches"]
    result=asyncio.run(gateway.execution_supervisor_authorized_status("b"*32,URL))
    assert result["advisory"] is None and not result["consent_matches"]
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda token:None)
    result=asyncio.run(gateway.execution_supervisor_authorized_status(chat,URL))
    assert not result["connector_authenticated"] and result["advisory"] is None
    assert len(calls)==1
