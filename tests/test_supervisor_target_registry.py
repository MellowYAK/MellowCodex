"""Independent target inventory, no changes to authorization or browser sending."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock
from copy import deepcopy
import pytest
from hub.bridge_controller import BridgeController
from hub.chatgpt_bridge import ChatGPTBridge
from hub.errors import ObservationError
from test_supervisor_service import setup

def test_ambiguous_target_does_not_open_or_select(tmp_path):
    bridge=ChatGPTBridge(tmp_path/"binding.json")
    url="https://chatgpt.com/c/exact"
    bridge.preferred_url=url
    bridge.browser=SimpleNamespace(tabs=AsyncMock(return_value={"tabs":[
        {"id":"a","url":url},{"id":"b","url":url}]}),
        new_tab=AsyncMock(),select_tab=AsyncMock())
    assert not asyncio.run(bridge.connect())["connected"]
    with pytest.raises(ObservationError,match="Multiple tabs"):
        asyncio.run(bridge.open_conversation(url))
    bridge.browser.new_tab.assert_not_called()
    bridge.browser.select_tab.assert_not_called()
    bridge.pending={"text":"unresolved"}
    with pytest.raises(ObservationError,match="pending message"):
        asyncio.run(bridge.open_conversation(url))
    assert bridge.pending=={"text":"unresolved"}

def test_new_exact_target_not_unrelated_tab(tmp_path):
    bridge=ChatGPTBridge(tmp_path/"binding.json")
    url="https://chatgpt.com/c/exact"
    wrong={"id":"wrong","url":"https://chatgpt.com/c/other"}
    correct={"id":"correct","url":url}
    bridge.browser=SimpleNamespace(tabs=AsyncMock(side_effect=[{"tabs":[]},
        {"tabs":[wrong,correct]}]),new_tab=AsyncMock(),show_selected=AsyncMock())
    bridge.connect=AsyncMock(return_value={"ready":True,"url":url})
    assert asyncio.run(bridge.open_conversation(url))["ready"]
    bridge.connect.assert_awaited_once_with("correct")
    bridge.browser.new_tab.assert_awaited_once_with(url)

def test_two_supervisors_one_inventory_no_mutation(tmp_path):
    store,chats,a,log,svc,anchor,plan,*_=setup(tmp_path)
    b=chats.create(chats.get(a)["project_id"])["id"]
    url_b="https://chatgpt.com/c/fixture-b"
    log.configure(b,"mcp",url=url_b)
    goal="Independent fixture B"
    log.append(b,"user","user_to_chatgpt",goal,key="request-b")
    request=log.list(b)[0]["id"]
    second=chats.submit(b,"Inspect B","inspect","fixture-b-anchor")
    plan_b=deepcopy(plan);plan_b.update(task_id=second["id"],goal=goal)
    svc.start(b,plan_b,request)
    log.save_session({"chat_id":b,"last_status_advisory_receipt":"historical-fixture"})
    controller=BridgeController.__new__(BridgeController)
    controller.engine=SimpleNamespace(store=store,lock=asyncio.Lock(),jobs={})
    controller.supervisor=svc;controller.transcript=log
    controller.state={"chat_id":a,"enabled":False}
    url=log.remote(a)
    targets=AsyncMock(return_value=[{"id":"a","url":url},{"id":"b","url":url_b}])
    controller.bridge=SimpleNamespace(bound_url=url,tab_id="a",pending=None,
        browser=SimpleNamespace(targets=targets),read=AsyncMock(),
        open_conversation=AsyncMock(),send=AsyncMock())
    before=[svc.read(a),svc.read(b)]
    result=asyncio.run(controller.supervisor_connections())
    rows={r["chat_id"]:r for r in result["connections"]}
    assert result["status"]=="observed" and not result["remote_sent"]
    assert rows[a]["status"]=="bound_target_present"
    assert rows[b]["status"]=="saved_target_not_bound"
    assert rows[b]["last_status_advisory_receipt"]=="historical-fixture"
    assert all(not r["send_ready"] for r in rows.values())
    targets.assert_awaited_once()
    assert [svc.read(a),svc.read(b)]==before
    controller.bridge.read.assert_not_called()
    controller.bridge.open_conversation.assert_not_called()
    controller.bridge.send.assert_not_called()

def test_mcp_inventory_route(monkeypatch):
    import hub.app as app
    import hub.mcp_gateway as gateway
    check=AsyncMock(return_value={"connections":[],"remote_sent":False})
    monkeypatch.setattr(app.app.state,"bridge",SimpleNamespace(supervisor_connections=check),raising=False)
    async def local(path,**kwargs):
        assert path=="/api/execution-supervisors/connections?include_deleted=true"
        return await app.execution_supervision_connections(True)
    monkeypatch.setattr(gateway,"local",local)
    assert not asyncio.run(gateway.execution_supervisor_connections(True))["remote_sent"]
    check.assert_awaited_once_with(True)
