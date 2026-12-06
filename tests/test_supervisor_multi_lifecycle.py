"""Focused real-SQLite acceptance of independent advisory supervision."""
import asyncio
from copy import deepcopy
from types import SimpleNamespace

from hub.agent_runtime_v2.supervisor_service import Supervisor
from hub.bridge_controller import BridgeController
from hub.store import Store
from test_supervisor_service import setup, reviewed


def test_two_active_supervisors_cancel_one_without_affecting_other(tmp_path):
    store, chats, a, log, svc, anchor_a, plan_a, _, _ = setup(tmp_path)
    (tmp_path / "second-project").mkdir()
    project = chats.project(str(tmp_path / "second-project"))["id"]
    b = chats.create(project)["id"]
    goal_b = "Independently verify the two effects of objective B"
    log.configure(b, "mcp", url="https://chatgpt.com/c/supervisor-fixture-b")
    log.append(b, "user", "user_to_chatgpt", goal_b, key="original-b")
    request_b = log.list(b)[0]["id"]
    anchor_b = chats.submit(b, "First B effect", "inspect", "fixture-b-first")
    plan_b = deepcopy(plan_a)
    plan_b.update(task_id=anchor_b["id"], goal=goal_b)
    plan_b["steps"][0]["acceptance"][0]["expected"]["result_equals"]["content"] = "C"
    plan_b["steps"][1]["acceptance"][0]["expected"]["result_equals"]["content"] = "D"
    plan_b["completion_criteria"][0]["expected"]["result_equals"]["content"] = "D"
    svc.start(b, plan_b, request_b)
    assert set(svc.active()) == {a, b}
    assert len(svc.list_supervisors()) == 2
    print("PASS: both independent supervisors active")

    reviewed(store, anchor_a, "A")
    reviewed(store, anchor_b, "C")
    controller = SimpleNamespace(supervisor=svc, _supervisor_poll_at=-100.0, state={})
    asyncio.run(BridgeController.supervisor_tick(controller))
    assert svc.read(a)["verified_steps"] == ["step1"]
    assert svc.read(b)["verified_steps"] == ["step1"]
    assert svc.read(a)["enabled"] and svc.read(b)["enabled"]
    print("PASS: one scheduler tick evaluates both independent records")

    original_b = svc.read(b)
    cancelled = svc.lifecycle(a, svc.read(a)["revision"], "cancel", user_confirmed=True)
    assert cancelled["state"] == "cancelled" and not cancelled["enabled"]
    assert svc.read(b) == original_b
    assert svc.active() == [b]
    assert store.get(anchor_a["id"])["state"] == "done"
    print("PASS: cancellation leaves B revision, settings, evidence and task A intact")

    reopened = Supervisor(Store(store.path))
    assert reopened.read(a)["state"] == "cancelled"
    assert reopened.read(b) == original_b
    second_b = chats.submit(b, "Second B effect", "inspect", "fixture-b-second")
    reviewed(store, second_b, "D")
    done_b = reopened.evaluate(b)
    assert done_b["state"] == "done" and not done_b["enabled"]
    assert done_b["verified_steps"] == ["step1", "step2"]
    assert reopened.read(a) == cancelled
    assert reopened.active() == []
    assert done_b["total_feedback"] == cancelled["total_feedback"] == 0
    print("PASS: persisted cancellation and independent B completion; no external sends")
