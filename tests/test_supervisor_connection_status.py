"""Read-only reconciliation of per-chat connections, no browser input."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock
import pytest
from hub.bridge_controller import BridgeController
from test_supervisor_service import setup

@pytest.mark.parametrize("case,expected",[
    ("bound","bound_target_present"),("unbound","saved_target_not_bound"),
    ("missing","saved_url_not_open"),("ambiguous","ambiguous_target"),
    ("busy","browser_busy"),("offline","browser_unavailable"),
    ("wrong_target","saved_target_not_bound"),
])
def test_connection_observation(tmp_path,case,expected):
    store,chats,chat,log,svc,*_=setup(tmp_path,True)
    url=log.remote(chat)
    before=svc.read(chat)
    controller=BridgeController.__new__(BridgeController)
    controller.engine=SimpleNamespace(store=store,lock=asyncio.Lock(),jobs={})
    controller.supervisor=svc;controller.transcript=log
    controller.state={"enabled":False,"chat_id":chat}
    targets=AsyncMock(return_value=[{"id":"one","url":url}])
    b=SimpleNamespace(bound_url=url,tab_id="one",pending=None,
                      browser=SimpleNamespace(targets=targets),
                      open_conversation=AsyncMock(),read=AsyncMock(),send=AsyncMock())
    controller.bridge=b
    if case=="unbound":b.bound_url=None
    if case=="missing":targets.return_value=[]
    if case=="ambiguous":b.bound_url=None;targets.return_value.append({"id":"two","url":url})
    if case=="busy":controller.state["enabled"]=True
    if case=="offline":targets.side_effect=RuntimeError("offline")
    if case=="wrong_target":b.tab_id="other"
    result=asyncio.run(controller.supervisor_connection_status(chat))
    assert result["status"]==expected
    assert result["binding_matches"]==(case=="bound")
    assert result["url"]==url and result["transport"]=="mcp"
    assert result["send_ready"] is False and result["remote_sent"] is False
    assert svc.read(chat)==before
    b.open_conversation.assert_not_called();b.read.assert_not_called();b.send.assert_not_called()
    if case=="busy":targets.assert_not_called()

def test_mcp_route_read_only(monkeypatch):
    import hub.app as app
    import hub.mcp_gateway as gateway
    check=AsyncMock(return_value={"status":"bound_target_present","send_ready":False})
    monkeypatch.setattr(app.app.state,"bridge",SimpleNamespace(supervisor_connection_status=check),raising=False)
    async def local(path,**kwargs):
        assert path=="/api/chats/0123456789abcdef0123456789abcdef/supervision/connection-status"
        return await app.execution_supervision_connection_status("0123456789abcdef0123456789abcdef")
    monkeypatch.setattr(gateway,"local",local)
    assert asyncio.run(gateway.execution_supervisor_connection_status("0123456789abcdef0123456789abcdef"))["send_ready"] is False
    check.assert_awaited_once_with("0123456789abcdef0123456789abcdef")
