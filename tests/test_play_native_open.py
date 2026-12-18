"""Native open transport refresh and exact target setup diagnostics."""
import asyncio
from unittest.mock import AsyncMock, Mock
from types import SimpleNamespace
import pytest
from hub.browser import Browser
from hub.chatgpt_bridge import ChatGPTBridge
from hub.errors import ObservationError

def test_native_open_refreshes_client_not_native_tabs(monkeypatch):
    b=Browser()
    b.tab_refs={"stale":object()}
    events=[]
    async def disconnect():events.append("disconnect")
    async def tabs():
        assert b.tab_refs=={}
        events.append("inventory")
        return {"tabs":[{"id":"new","url":"https://chatgpt.com/"}]}
    p=SimpleNamespace(communicate=AsyncMock(return_value=(b"",b"")),returncode=0)
    spawn=AsyncMock(return_value=p)
    monkeypatch.setattr(asyncio,"create_subprocess_exec",spawn)
    monkeypatch.setattr(asyncio,"sleep",AsyncMock())
    b.disconnect=disconnect;b.tabs=tabs
    assert asyncio.run(b.new_tab("https://chatgpt.com/"))["tabs"][0]["id"]=="new"
    assert events==["disconnect","inventory"]
    spawn.assert_awaited_once()

def test_uncertain_native_open_does_not_reopen(monkeypatch):
    b=Browser()
    p=SimpleNamespace(communicate=AsyncMock(side_effect=TimeoutError),kill=Mock(),wait=AsyncMock())
    spawn=AsyncMock(return_value=p)
    monkeypatch.setattr(asyncio,"create_subprocess_exec",spawn)
    b.disconnect=AsyncMock();b.tabs=AsyncMock()
    with pytest.raises(ObservationError,match="inspect existing tabs"):
        asyncio.run(b.new_tab("https://chatgpt.com/"))
    spawn.assert_awaited_once();p.kill.assert_called_once()
    b.disconnect.assert_not_called();b.tabs.assert_not_called()

def test_new_tab_returned_inventory_reused(tmp_path):
    b=ChatGPTBridge(tmp_path/"binding.json")
    url="https://chatgpt.com/"
    b.browser=SimpleNamespace(tabs=AsyncMock(return_value={"tabs":[]}),
        new_tab=AsyncMock(return_value={"tabs":[{"id":"new","url":url}]}),
        show_selected=AsyncMock())
    b.connect=AsyncMock(return_value={"ready":True,"url":url})
    assert asyncio.run(b.open_conversation())["ready"]
    assert b.opening_stage=="ready"
    b.browser.tabs.assert_awaited_once()
    b.browser.new_tab.assert_awaited_once_with(url)
    b.connect.assert_awaited_once_with("new")

def test_connection_timeout_retains_phase_and_no_second_open(tmp_path):
    b=ChatGPTBridge(tmp_path/"binding.json")
    b.browser=SimpleNamespace(tabs=AsyncMock(return_value={"tabs":[]}),
        new_tab=AsyncMock(return_value={"tabs":[{"id":"new","url":"https://chatgpt.com/"}]}),
        show_selected=AsyncMock())
    b.connect=AsyncMock(side_effect=TimeoutError)
    with pytest.raises(TimeoutError):asyncio.run(b.open_conversation())
    assert b.opening_stage=="new_target_connect"
    b.browser.new_tab.assert_awaited_once();b.browser.show_selected.assert_not_called()
