"""Focused regression of explicit local observation during a live action."""
import asyncio
import json
from types import SimpleNamespace

import pytest

from hub.agent_runtime_v2.supervisor_advisor import basis,local_review_token,review_plan
from hub.store import Conflict
from test_supervisor_review_basis import active


@pytest.mark.parametrize("boundary",["live","stale","ended"])
def test_active_observation_preserves_pending_effect_fence(tmp_path,monkeypatch,boundary):
    store,chat,svc,running,_,_=active(tmp_path)
    action=store.begin_action(running["id"],"run_shell",{"command":"existing action"})
    state=svc.evaluate(chat)
    snapshot,_,_,digest=basis(svc,chat)
    token=local_review_token(snapshot,digest)
    monkeypatch.setattr("hub.model_settings.load_settings",lambda:SimpleNamespace(inference_enabled=True))
    calls=[]
    finished=[boundary=="stale"]
    job=SimpleNamespace(done=lambda:finished[0])
    async def infer(messages,catalog,**kwargs):
        assert not catalog and kwargs["task_id"] is None
        assert "Observe only the current running task" in messages[-1]["content"]
        calls.append(messages)
        if boundary=="ended":
            finished[0]=True
        return {"content":json.dumps(dict(classification="incomplete",
            explanation="The current action is still unverified.",next_step_id="step2",
            evidence_action_ids=[]))},{"model":"fixture-model"}
    engine=SimpleNamespace(supervisor_review_lock=asyncio.Lock(),jobs={running["id"]:job},chat=infer)
    if boundary=="ended":
        with pytest.raises(Conflict):
            asyncio.run(review_plan(engine,svc,chat,state["revision"],expected_basis=token))
        assert len(calls)==1 and not svc.read(chat).get("semantic_review")
        return
    result=asyncio.run(review_plan(engine,svc,chat,state["revision"],expected_basis=token))
    assert result["review"]["classification"]=="blocked"
    assert not result["review"]["next_step_id"] and result["advisory_only"]
    assert store.get(running["id"])["state"]=="running"
    assert svc.read(chat)["enabled"] and svc.read(chat)["verified_steps"]==["step1"]
    if boundary=="stale":
        assert not calls and not svc.read(chat).get("semantic_review")
        return
    review=svc.read(chat)["semantic_review"]
    assert len(calls)==1 and review["model"]=="fixture-model"
    assert review["active_work_observation"] and review["active_task_ids"]==[running["id"]]
    assert review["active_action_ids"]==[action]
    assert review["review_started_at"]<=review["recorded_at"]
    assert not review["execution_authorized"] and not review["continuation_authorized"] and not review["remote_sent"]
    assert not svc.read(chat)["automatic_feedback"] and svc.read(chat)["last_feedback_receipt"] is None
