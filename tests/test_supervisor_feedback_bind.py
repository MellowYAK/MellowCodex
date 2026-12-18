"""Owner-operated binding is distinct from delivery and PLAY."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest
from hub.bridge_controller import BridgeController
from hub.store import Conflict
from test_supervisor_service import setup


def test_feedback_bind_preserves_mcp_and_does_not_send(tmp_path):
    store,chats,chat,log,svc,*_=setup(tmp_path)
    url=log.remote(chat)
    assert log.connection(chat)["transport"]=="mcp"
    controller=BridgeController.__new__(BridgeController)
    controller.engine=SimpleNamespace(store=store,lock=asyncio.Lock(),jobs={})
    controller.supervisor=svc
    controller.transcript=log
    controller.state={"enabled":False}
    controller.save=Mock()
    browser=SimpleNamespace(bound_url=None,pending=None,
        read=AsyncMock(return_value={"url":url,"composer":True}),send=AsyncMock())
    async def open_exact(target):
        assert target==url
        browser.bound_url=target
    browser.open_conversation=AsyncMock(side_effect=open_exact)
    controller.bridge=browser
    before=svc.read(chat)
    result=asyncio.run(controller.bind_feedback_context(chat,before["revision"],url))
    assert result["binding_verified"] and result["remote_sent"] is False
    assert controller.state["chat_id"]==chat and not controller.state["enabled"]
    assert log.connection(chat)["transport"]=="mcp"
    assert svc.read(chat)==before
    browser.send.assert_not_called()
    browser.open_conversation.assert_awaited_once_with(url)
    with pytest.raises(Conflict):
        asyncio.run(controller.bind_feedback_context(chat,before["revision"],url+"-wrong"))
    controller.state["pending_outbound_text"]="unresolved"
    with pytest.raises(Conflict):
        asyncio.run(controller.bind_feedback_context(chat,before["revision"],url))
    controller.state["pending_outbound_text"]=None
    browser.read.return_value={"url":url+"-wrong","composer":True}
    with pytest.raises(Conflict):
        asyncio.run(controller.bind_feedback_context(chat,before["revision"],url))
    browser.send.assert_not_called()
    assert svc.read(chat)==before
