"""Bootstrap failure cannot become task feedback or replay its draft."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock
import pytest
from hub.bridge_controller import BridgeController
from hub.store import Store

def controller(tmp_path,bridge):
    return BridgeController(SimpleNamespace(store=Store(tmp_path/"db.sqlite3"),
        runner=SimpleNamespace(chatgpt=bridge),lock=asyncio.Lock()))

@pytest.mark.parametrize("draft",["","Bootstrap pending"])
def test_uncertain_bootstrap_preserves_evidence_without_submit(tmp_path,draft):
    bridge=SimpleNamespace(connect=AsyncMock(return_value={"ready":True}),
        read=AsyncMock(return_value={"draft":draft,"composer":True,"generating":False,"user_messages":[]}),
        submit_owned_draft=AsyncMock())
    c=controller(tmp_path,bridge)
    c.state.update(enabled=False,phase="send_uncertain",continuous=True,
        play_bootstrap="submission_uncertain",outbound_stage="preparing",
        pending_outbound_text="Bootstrap pending")
    assert not asyncio.run(c.reconcile_submission())
    assert c.state["phase"]=="connection_attention"
    assert not c.state["enabled"]
    assert c.state["pending_outbound_text"]=="Bootstrap pending"
    assert c.state["play_bootstrap"]=="submission_uncertain"
    bridge.submit_owned_draft.assert_not_called()
    bridge.connect.assert_not_called()
    bridge.read.assert_not_called()

@pytest.mark.parametrize("phase",["waiting_task","sending_feedback"])
def test_invalid_task_phase_fails_closed_without_browser(tmp_path,phase):
    bridge=SimpleNamespace(connect=AsyncMock(),read=AsyncMock(),send=AsyncMock())
    c=controller(tmp_path,bridge)
    c.state.update(enabled=True,phase=phase,continuous=True,play_bootstrap="submission_uncertain",
        outbound_stage="preparing",own_texts=["Bootstrap pending"])
    asyncio.run(c.tick())
    assert c.state["phase"]=="connection_attention" and not c.state["enabled"]
    assert c.state["own_texts"]==["Bootstrap pending"]
    bridge.connect.assert_not_called();bridge.read.assert_not_called();bridge.send.assert_not_called()
