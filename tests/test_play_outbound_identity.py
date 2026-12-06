"""Journal identity and same-target pre-submission checks."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock
import pytest
from hub.bridge_controller import BridgeController
from hub.chatgpt_bridge import ChatGPTBridge,SubmissionBlocked
from hub.conversations import Conversations
from hub.store import Store

def test_outbound_identity_persists_before_fill(tmp_path):
    store=Store(tmp_path/"db.sqlite3");chats=Conversations(store)
    chat=chats.create(chats.project(str(tmp_path))["id"])
    bridge=SimpleNamespace(tab_id="exact-target",browser=SimpleNamespace(instance="browser-instance"),pending={"user_ids":[]})
    c=BridgeController(SimpleNamespace(store=store,runner=SimpleNamespace(chatgpt=bridge),lock=asyncio.Lock()))
    c.state["chat_id"]=chat["id"]
    c.record_outbound("fixture")
    assert c.state["outbound_target_id"]=="exact-target"
    assert c.state["outbound_browser_instance"]=="browser-instance"
    assert c.state["outbound_stage"]=="preparing"
    bridge.opening_stage="send_fill"
    c.record_send_failure(TimeoutError())
    assert c.state["send_failure_stage"]=="send_fill"
    assert c.state["pending_outbound_text"]=="fixture"
    assert c.state["error"]=="TimeoutError"

def test_target_change_before_fill_blocks_existing_sender(tmp_path):
    b=ChatGPTBridge(tmp_path/"binding.json");b.tab_id="target"
    composer=SimpleNamespace(fill=AsyncMock())
    page=SimpleNamespace(url="https://chatgpt.com/",locator=lambda _:composer)
    b.browser=SimpleNamespace(page=page,instance="instance")
    async def reconnect():b.browser.page=object()
    b.browser.connect=reconnect
    b.read=AsyncMock(return_value={"url":page.url,"composer":True,"draft":"","generating":False,"replies":[],"users":[]})
    with pytest.raises(SubmissionBlocked,match="target changed"):
        asyncio.run(b.send("fixture"))
    composer.fill.assert_not_called()
    assert b.opening_stage=="send_viewport"

def test_recovery_does_not_bind_restarted_browser(tmp_path):
    bridge=SimpleNamespace(browser=SimpleNamespace(instance="new"),connect=AsyncMock(),read=AsyncMock())
    c=BridgeController(SimpleNamespace(store=Store(tmp_path/"db.sqlite3"),runner=SimpleNamespace(chatgpt=bridge),lock=asyncio.Lock()))
    c.state.update(continuous=True,pending_outbound_text="fixture",outbound_target_id="old-target",outbound_browser_instance="old")
    assert not asyncio.run(c.reconcile_submission())
    bridge.connect.assert_not_called()
