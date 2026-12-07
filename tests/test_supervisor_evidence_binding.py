"""Focused regression for Stage 6 false completion using one shell action."""
from copy import deepcopy
import pytest

from hub.agent_runtime_v2.contracts import TaskPlan
from hub.agent_runtime_v2.supervisor_service import utc
from hub.agent_runtime_v2.verifier import verify_plan
from test_supervisor_service_release import setup
import time


A = "Get-Content -LiteralPath 'docs/EXECUTION_SUPERVISOR.md' -TotalCount 1"
B = "Get-Content -LiteralPath 'VALIDATION.md' -TotalCount 1"
OUT_A = "# Execution Supervisor ? 0.30.0 source candidate\\r\\n"
OUT_B = "## Validation\\r\\n"


def criterion(cid, result, **binding):
    return dict(id=cid, description=cid, verifier_type="custom",
                expected=dict(tool="run_shell",result_equals=result,**binding))


def record(store,task,command,output):
    action=store.begin_action(task["id"],"run_shell",{"command":command,"shell":"powershell","timeout":60})
    store.end_action(action,{"exit_code":0,"truncated":False,"output":output})
    store.event(task["id"],"verification",{"checks":[{"passed":True}],"attempt_action_ids":[action]})
    store.update(task["id"],state="done",result="actual fixture read")
    store.event(task["id"],"review_decision",{"decision":"approve"})
    return action


def test_original_false_completion_and_exact_argument_binding(tmp_path):
    store,chats,chat,_,svc,anchor,plan,_,request=setup(tmp_path,start_supervisor=False)
    aid=record(store,anchor,A,OUT_A)
    plan["steps"][0]["acceptance"]=[criterion("first",{"exit_code":0,"output":OUT_A},source_task_id=anchor["id"])]
    plan["steps"][1]["acceptance"]=[criterion("second",{"exit_code":0,"truncated":False})]
    plan["completion_criteria"]=[criterion("final-a",{"output":OUT_A},source_task_id=anchor["id"]),
                                  criterion("final-b",{"exit_code":0,"truncated":False})]
    with pytest.raises(ValueError,match="generic success metadata"):
        svc.start(chat,plan,request)
    assert svc.read(chat)["revision"]==0
    # Legacy active records must also fail closed, not merely new registrations.
    legacy=TaskPlan.model_validate(plan)
    now=utc(time.time())
    evidence=svc.evidence({"request_created":0},legacy,svc.tasks(chat),now)
    report=verify_plan(legacy,evidence,at=now)
    assert not report.completed and dict(report.steps)=={"step1":True,"step2":False}
    assert "step2:second" in report.missing_criteria and "final:final-b" in report.missing_criteria
    assert {e.tool_call_id for e in evidence}=={aid}
    # A second independent read requires its actual arguments; the first
    # approved action is still permitted to prove the matching final criterion.
    plan["steps"][1]["acceptance"]=[criterion("second",{"exit_code":0,"truncated":False},args_equals={"command":B})]
    plan["completion_criteria"][1]=criterion("final-b",{"exit_code":0,"truncated":False},args_equals={"command":B})
    svc.start(chat,plan,request)
    partial=svc.evaluate(chat)
    assert partial["enabled"] and partial["verified_steps"]==["step1"]
    assert set(partial["missing_criteria"])=={"step2:second","final:final-b"}
    second=chats.submit(chat,"Read B","inspect","stage6-binding-b")
    bid=record(store,second,B,OUT_B)
    done=svc.evaluate(chat)
    assert done["state"]=="done" and done["verified_steps"]==["step1","step2"]
    proof={e["criterion_id"]:e["action_id"] for e in done["review_context"]["verified_evidence"]}
    assert proof=={"first":aid,"second":bid,"final-a":aid,"final-b":bid}
    assert not done["automatic_feedback"] and done["last_feedback_receipt"] is None


@pytest.mark.parametrize("explicit_reuse",[False,True])
def test_action_cannot_prove_two_independent_steps(tmp_path,explicit_reuse):
    store,chats,chat,_,svc,anchor,plan,_,request=setup(tmp_path,start_supervisor=False)
    aid=record(store,anchor,A,OUT_A)
    one=criterion("first",{"output":OUT_A},args_equals={"command":A})
    two=criterion("second",{"output":OUT_A},args_equals={"command":A})
    if explicit_reuse:
        two["expected"].update(source_action_id=aid,reuse_from_step="step1",
                               reuse_reason="The same recorded heading proves this dependent check")
    plan["steps"][0]["acceptance"]=[one]
    plan["steps"][1]["acceptance"]=[two]
    plan["completion_criteria"]=[criterion("final",{"output":OUT_A},args_equals={"command":A})]
    svc.start(chat,plan,request)
    state=svc.evaluate(chat)
    if explicit_reuse:
        assert state["state"]=="done"
        return
    assert state["verified_steps"]==["step1"] and state["enabled"]
    second=chats.submit(chat,"Separate read","inspect","stage6-distinct-action")
    bid=record(store,second,A,OUT_A)
    done=svc.evaluate(chat)
    assert done["state"]=="done"
    proof={e["criterion_id"]:e["action_id"] for e in done["review_context"]["verified_evidence"]}
    assert proof["first"]==aid and proof["second"]==bid


def test_dependency_and_exact_file_path(tmp_path):
    store,chats,chat,_,svc,anchor,plan,_,request=setup(tmp_path,start_supervisor=False)
    act=store.begin_action(anchor["id"],"read_file",{"path":"VALIDATION.md"})
    store.end_action(act,{"content":"heading"})
    store.event(anchor["id"],"verification",{"checks":[{"passed":True}],"attempt_action_ids":[act]})
    store.update(anchor["id"],state="done",result="fixture")
    store.event(anchor["id"],"review_decision",{"decision":"approve"})
    for step,cid,path in zip(plan["steps"],("first","second"),("docs/EXECUTION_SUPERVISOR.md","VALIDATION.md")):
        step["acceptance"]=[dict(id=cid,description=cid,verifier_type="custom",
             expected={"tool":"read_file","args_equals":{"path":path},"result_equals":{"content":"heading"}})]
    plan["completion_criteria"]=[deepcopy(plan["steps"][1]["acceptance"][0])]
    plan["completion_criteria"][0]["id"]="final"
    svc.start(chat,plan,request)
    state=svc.evaluate(chat)
    assert state["enabled"] and state["verified_steps"]==[]
    assert "step1:first" in state["missing_criteria"] and "step2:second" in state["missing_criteria"]
