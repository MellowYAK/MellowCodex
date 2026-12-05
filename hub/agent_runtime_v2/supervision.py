"""Decision policy for objective supervision; reuses the V2 plan verifier.

No dispatch, browser input, polling, storage or permission changes occur here.
Inputs are trusted runtime observations, not model or page instructions.
The caller must persist feedback receipts and recheck authorization at dispatch.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable, Literal

from .contracts import Evidence, TaskPlan
from .verifier import verify_plan


@dataclass(frozen=True)
class Observation:
    observed_at: datetime
    last_activity_at: datetime
    remote_state: Literal["idle", "running", "unknown"]
    connected: bool = False
    bound_chat_verified: bool = False
    automatic_feedback_authorized: bool = False
    enabled: bool = True
    user_paused: bool = False
    awaiting_user_or_approval: bool = False
    policy_blocked: bool = False
    pending_effect: bool = False
    pending_feedback: bool = False
    active_tool: bool = False
    user_draft_present: bool = False
    rate_limited: bool = False
    repeated_work: bool = False
    scope_drift: bool = False
    index_due: bool = False
    checkpoint_due: bool = False
    last_feedback_at: datetime | None = None
    feedback_since_progress: int = 0
    total_feedback: int = 0


@dataclass(frozen=True)
class SupervisionDecision:
    state: str
    reason: str
    remaining_steps: tuple[str, ...]
    missing_criteria: tuple[str, ...]
    guidance: str = ""
    recommend_send: bool = False


def assess(plan: TaskPlan, evidence: Iterable[Evidence], obs: Observation, *,
           now: datetime, idle_seconds: int = 30, max_no_progress: int = 3,
           max_feedback: int = 20) -> SupervisionDecision:
    """Decide at a safe turn boundary using independently verified evidence.

    Silence is not an idle signal. A recommendation is not authorization to
    send; only the existing bound transport may dispatch after revalidation.
    Feedback budgets must be reset only by verified progress or a new user goal.
    """
    times = [now, obs.observed_at, obs.last_activity_at]
    if obs.last_feedback_at is not None:
        times.append(obs.last_feedback_at)
    if any(t.tzinfo is None or t.utcoffset() is None for t in times):
        raise ValueError("Timezone-aware observations required")
    if not 10 <= idle_seconds <= 3600 or not 1 <= max_no_progress <= 10 or not 1 <= max_feedback <= 100:
        raise ValueError("Invalid feedback limits")
    if obs.feedback_since_progress < 0 or obs.total_feedback < obs.feedback_since_progress:
        raise ValueError("Invalid feedback counters")
    report = verify_plan(plan, evidence, at=now)
    remaining = tuple(sid for sid, passed in report.steps if not passed)

    def result(state, reason, guidance="", send=False):
        return SupervisionDecision(state, reason, remaining, report.missing_criteria, guidance, send)

    if not obs.enabled or obs.user_paused:
        return result("paused", "disabled_or_user_paused")
    if obs.policy_blocked or obs.awaiting_user_or_approval or obs.rate_limited:
        return result("waiting_user", "approval_policy_or_rate_limit")
    if obs.pending_effect or obs.pending_feedback:
        return result("waiting", "reconcile_existing_effect_or_feedback")
    if not (obs.last_activity_at <= obs.observed_at <= now) or (
            obs.last_feedback_at is not None and obs.last_feedback_at > now):
        return result("waiting", "inconsistent_observation_time")
    if now - obs.observed_at > timedelta(seconds=10):
        return result("waiting", "stale_observation")
    if obs.active_tool or obs.remote_state == "running":
        return result("working", "active_execution")
    if not obs.connected or not obs.bound_chat_verified or obs.remote_state != "idle":
        return result("waiting", "idle_or_binding_unconfirmed")
    if obs.user_draft_present:
        return result("waiting", "user_draft_present")
    if report.completed and not remaining and not report.missing_criteria and not obs.index_due and not obs.checkpoint_due:
        return result("done", "original_goal_verified")
    if now - obs.last_activity_at < timedelta(seconds=idle_seconds):
        return result("waiting", "idle_grace_period")
    if obs.last_feedback_at is not None and now - obs.last_feedback_at < timedelta(seconds=idle_seconds):
        return result("waiting", "feedback_cooldown")
    if obs.feedback_since_progress >= max_no_progress or obs.total_feedback >= max_feedback:
        return result("attention", "feedback_budget_exhausted")
    passed = {sid for sid, ok in report.steps if ok}
    ready = next((s.id for s in plan.steps if s.id in remaining and all(d in passed for d in s.dependencies)), None)
    if obs.scope_drift:
        reason, guidance = "scope_drift", "Return to the original authorized objective. Defer unrelated work."
    elif obs.repeated_work:
        reason, guidance = "repeated_work", "Reuse valid evidence. Stop the redundant check and choose a relevant next action."
    elif obs.index_due or obs.checkpoint_due:
        reason, guidance = "continuity_due", "Update the existing index and continuation checkpoint for actual changes; do not create a competing record."
    elif ready:
        reason, guidance = "unfinished_step", "Continue the next unfinished authorized step using the existing plan and evidence."
    else:
        reason, guidance = "final_evidence_missing", "Resolve only the remaining acceptance evidence; report genuine blockers without bypassing controls."
    return result("feedback", reason, guidance, obs.automatic_feedback_authorized)
