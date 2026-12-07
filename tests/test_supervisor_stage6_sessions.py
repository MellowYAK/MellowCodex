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
    assert first["reviewer_session_id"] == "local-" + first["supervisor_id"]
    assert first["provider_capabilities"]["can_create_session"] is True
    assert first["remote_sent"] is False
    assert service.provision(chat, anchor_task_id=anchor["id"], user_confirmed=True)["revision"] == state["revision"]
    assert service.read(chat)["revision"] == state["revision"]
    with pytest.raises(Conflict):
        service.provision(chat, anchor_task_id="another-task", user_confirmed=True)
    with pytest.raises(ValueError):
        service.provision(chat, user_confirmed=False)
    updated = service.provision(chat, anchor_task_id=anchor["id"],
                                template_ids=["loops"], guidance="Avoid repeat checks",
                                user_confirmed=True)
    assert updated["revision"] == state["revision"] + 1
    assert updated["supervision_profile"]["templates"][0]["id"] == "loops"
    assert updated["supervision_profile"]["guidance"][-1] == "Avoid repeat checks"
