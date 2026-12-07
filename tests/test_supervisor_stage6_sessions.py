"""Focused session projection and idempotent provisioning checks."""
import pytest

from hub.agent_runtime_v2.supervisor_sessions import session_status
from hub.store import Conflict
from test_supervisor_service import setup, URL


def test_existing_supervisor_reused_and_capabilities_are_honest(tmp_path):
    _, _, chat, _, service, anchor, _, state, _ = setup(tmp_path)
    first = session_status(service, chat)
    assert first["worker_chat_url"] == URL
    assert first["objective_id"] == anchor["id"]
    assert first["reviewer_session_id"] is None
    assert first["provider_capabilities"]["can_create_session"] is False
    assert first["remote_sent"] is False
    assert service.provision(chat, anchor_task_id=anchor["id"], user_confirmed=True)["revision"] == state["revision"]
    assert service.read(chat)["revision"] == state["revision"]
    with pytest.raises(Conflict):
        service.provision(chat, anchor_task_id="another-task", user_confirmed=True)
    with pytest.raises(ValueError):
        service.provision(chat, user_confirmed=False)
