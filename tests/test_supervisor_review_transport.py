"""Focused regressions for live MCP review timeout and exchange discovery."""
import asyncio
import importlib

import httpx
import pytest

from hub.agent_runtime_v2.supervisor_chatgpt import configure_provider, prepare_exchange, approve_mcp_handoff
from hub.agent_runtime_v2.supervisor_sessions import session_status
from test_supervisor_service import setup, reviewed


@pytest.mark.parametrize("failure",["timeout","conflict",None])
def test_review_now_transport_does_not_replay(monkeypatch,failure):
    gateway=importlib.import_module("hub.mcp_gateway")
    calls=[]
    async def local(path,data=None,timeout=15):
        calls.append((path,data,timeout))
        if path.endswith("/review-now"):
            if failure=="timeout":raise httpx.ReadTimeout("response delayed")
            if failure=="conflict":raise gateway.LocalStateConflict("stale revision")
            return {"current":True,"review":{"classification":"incomplete"}}
        return {"state":{"revision":8},"semantic_review":{"current":True,"review":{"classification":"incomplete"}}}
    monkeypatch.setattr(gateway,"local",local)
    result=asyncio.run(gateway.execution_supervisor_review_now("a"*32,7))
    assert calls[0][2]==80
    if failure is None:
        assert result["current"] and len(calls)==1
    else:
        assert len(calls)==2 and calls[1][1] is None
        assert result["state"]==("review_outcome_unknown" if failure=="timeout" else "revision_conflict")
        assert result["current_revision"]==8 and not result["retry_performed"]
        assert result["semantic_review"]["current"]


def test_exchange_discovery_does_not_grant_sharing(tmp_path):
    store,_,chat,_,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,chat,state["revision"])
    view=session_status(svc,chat)
    exchange=view["review_exchange"]
    assert exchange["review_id"]==preview["review_id"]
    assert exchange["context_digest"]==preview["context_digest"]
    assert exchange["state"]=="awaiting_owner_approval"
    assert "prompt" not in exchange and not exchange["continuation_authorized"]
    assert not view["connection_requirements"]["owner_approval_via_mcp_supported"]
    assert not view["connection_requirements"]["actual_client_url_required"]
    # The existing owner-controlled approval, not discovery, changes eligibility.
    approve_mcp_handoff(svc,chat,preview["revision"],preview["review_id"],preview["context_digest"],True)
    assert session_status(svc,chat)["review_exchange"]["state"]=="approved_for_fetch"
    assert not session_status(svc,chat)["remote_sent"]
