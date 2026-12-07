"""A tool-free review may use completed evidence while execution continues."""
import asyncio
import json
from types import SimpleNamespace

from hub.agent_runtime_v2.supervisor_advisor import maybe_review
from test_supervisor_service import setup, reviewed


def test_review_of_active_task_is_advisory_and_cannot_propose_execution(tmp_path, monkeypatch):
    store, chats, chat, _, service, anchor, _, _, _ = setup(tmp_path)
    reviewed(store, anchor, "A")
    running = chats.submit(chat, "Second fixture effect", "inspect", "stage6-active")
    store.update(running["id"], state="running")
    state = service.evaluate(chat)
    assert state["review_context"]["advisory"]["classification"] == "working"
    state = service.apply_profile(chat, state["revision"], template_ids=["loops"],
                                  guidance="Avoid redundant checks", user_confirmed=True)
    state = service.configure(chat, state["revision"], automatic_review=True)
    state = service.evaluate(chat)
    monkeypatch.setattr("hub.model_settings.load_settings",
                        lambda: SimpleNamespace(inference_enabled=True))
    monkeypatch.setattr("hub.resources.Resources",
                        lambda: SimpleNamespace(status=lambda: {"leases": []}))
    calls = []

    async def chat_model(messages, catalog, **kwargs):
        calls.append(messages)
        assert not catalog and kwargs["task_id"] is None
        assert "Avoid redundant checks" in messages[1]["content"]
        return ({"content": json.dumps({"classification": "incomplete",
                  "explanation": "Step one is recorded; step two remains open.",
                  "next_step_id": "step2", "evidence_action_ids": []})},
                {"model": "synthetic-review-only"})

    engine = SimpleNamespace(supervisor_review_lock=asyncio.Lock(), chat=chat_model)
    result = asyncio.run(maybe_review(engine, service, chat))
    assert len(calls) == 1
    assert result["semantic_review"]["next_step_id"] == ""
    assert result["semantic_review"]["advisory_only"] is True
    pulled = service.pull_advisory(chat)
    assert pulled["advisory"]["semantic_review"]["classification"] == "incomplete"
    assert pulled["advisory"]["semantic_review"]["next_step_id"] == ""
    assert pulled["continuation_authorized"] is False
    assert store.get(running["id"])["state"] == "running"
