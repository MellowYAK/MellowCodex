"""Objective-supervision acceptance: real V2 verification, no transport sends."""
from dataclasses import replace
from datetime import datetime, timezone, timedelta

import pytest

from hub.agent_runtime_v2.contracts import AcceptanceCriterion, Evidence, PlanStep, TaskPlan
from hub.agent_runtime_v2.supervision import Observation, assess

NOW = datetime(2026, 12, 5, 10, 0, tzinfo=timezone.utc)
def criterion(name):
    return AcceptanceCriterion(id=name, description=name, verifier_type="custom", evidence_freshness_ms=60000)

PLAN = TaskPlan(task_id="stage6", version=1, goal="Complete stage six only",
    steps=[PlanStep(id="6.1", plan_version=1, objective="Implement", acceptance=[criterion("implemented")]),
           PlanStep(id="6.2", plan_version=1, objective="Verify", dependencies=["6.1"], acceptance=[criterion("verified")])],
    completion_criteria=[criterion("whole_goal")])

def evidence(step, cid, **kw):
    fields = dict(evidence_id=step+cid, task_id="stage6", step_id=step, source="tool",
        observed_at=NOW, content_hash="test", sanitized_payload={"criterion_id":cid, "verified":True},
        provenance={"plan_version":1, "status":"SUCCESS", "verified_by":"deterministic"})
    fields.update(kw)
    return Evidence(**fields)

PARTIAL = [evidence("6.1", "implemented")]
COMPLETE = PARTIAL + [evidence("6.2", "verified"), evidence("6.2", "whole_goal")]
IDLE = Observation(observed_at=NOW, last_activity_at=NOW-timedelta(seconds=40), remote_state="idle",
    connected=True, bound_chat_verified=True, automatic_feedback_authorized=True)

def decide(items=PARTIAL, obs=IDLE, **kw):
    return assess(PLAN, items, obs, now=NOW, **kw)

def test_partial_goal_continues_only_at_verified_idle_boundary():
    d = decide()
    assert d.state == "feedback" and d.recommend_send
    assert d.remaining_steps == ("6.2",)
    assert "final:whole_goal" in d.missing_criteria

def test_complete_goal_stops_feedback():
    d = decide(COMPLETE)
    assert d.state == "done" and not d.recommend_send

@pytest.mark.parametrize("changes", [
    {"remote_state":"unknown"}, {"remote_state":"running"}, {"active_tool":True},
    {"connected":False}, {"bound_chat_verified":False}, {"user_paused":True},
    {"awaiting_user_or_approval":True}, {"policy_blocked":True}, {"pending_effect":True},
    {"pending_feedback":True}, {"rate_limited":True}, {"user_draft_present":True},
    {"enabled":False}, {"observed_at":NOW-timedelta(seconds=11)},
    {"last_activity_at":NOW-timedelta(seconds=10)},
    {"last_feedback_at":NOW-timedelta(seconds=10)}, {"feedback_since_progress":3,"total_feedback":3},
    {"total_feedback":20},
])
def test_no_send_on_unsafe_or_unconfirmed_boundary(changes):
    assert not decide(obs=replace(IDLE, **changes)).recommend_send

def test_recommendation_without_consent_is_not_send():
    d = decide(obs=replace(IDLE, automatic_feedback_authorized=False))
    assert d.state == "feedback" and not d.recommend_send

@pytest.mark.parametrize("changes,reason", [
    ({"scope_drift":True},"scope_drift"), ({"repeated_work":True},"repeated_work"),
    ({"index_due":True},"continuity_due"), ({"checkpoint_due":True},"continuity_due")
])
def test_targeted_reminders(changes, reason):
    assert decide(obs=replace(IDLE, **changes)).reason == reason

def test_unrecorded_changes_prevent_final_completion():
    assert decide(COMPLETE, replace(IDLE, index_due=True)).state == "feedback"

def test_model_claim_or_old_plan_cannot_complete():
    claimed = evidence("6.2","whole_goal",source="worker")
    assert decide(COMPLETE[:-1]+[claimed]).state != "done"
    old = evidence("6.2","whole_goal",provenance={"plan_version":0,"status":"SUCCESS","verified_by":"deterministic"})
    assert decide(COMPLETE[:-1]+[old]).state != "done"

def test_pending_effect_prevents_done_even_with_complete_evidence():
    assert decide(COMPLETE, replace(IDLE,pending_effect=True)).state == "waiting"

def test_invalid_budget_rejected():
    with pytest.raises(ValueError): decide(idle_seconds=0)
