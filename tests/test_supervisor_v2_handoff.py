"""Independent reviewer handoff; original acceptance files unchanged."""
import pytest
from hub.store import Conflict
from test_supervisor_service import setup, reviewed


def test_approved_mcp_handoff_exact_preview_and_expiry(tmp_path,monkeypatch):
    import hub.agent_runtime_v2.supervisor_chatgpt as ext

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=ext.configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=ext.prepare_exchange(svc,chat,state["revision"])
    args=(svc,chat,preview["review_id"],preview["context_digest"])
    with pytest.raises(Conflict):
        ext.fetch_mcp_handoff(*args)
    with pytest.raises(ValueError):
        ext.approve_mcp_handoff(svc,chat,preview["revision"],preview["review_id"],preview["context_digest"],False)
    grant=ext.approve_mcp_handoff(svc,chat,preview["revision"],preview["review_id"],preview["context_digest"],True)
    fetched=ext.fetch_mcp_handoff(*args)
    assert fetched["prompt"]==preview["prompt"]
    assert fetched["transport"]=="approved_mcp_pull"
    assert fetched["advisory_only"] and not fetched["remote_sent"]
    assert svc.read(chat)["verified_steps"]==["step1"]
    monkeypatch.setattr(ext.time,"time",lambda:grant["expires_at"]+1)
    with pytest.raises(Conflict):
        ext.fetch_mcp_handoff(*args)
