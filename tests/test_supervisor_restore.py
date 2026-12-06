"""Restore the same archived record with no delivery or execution authority."""
import asyncio
from types import SimpleNamespace
import pytest
from hub.store import Conflict, Store
from hub.agent_runtime_v2.supervisor_service import Supervisor
from test_supervisor_service import setup, reviewed

def test_restore_preserves_identity_and_evidence(tmp_path):
    store,chats,a,log,svc,anchor,plan,_,_=setup(tmp_path,True)
    reviewed(store,anchor,"A")
    before=svc.evaluate(a)
    assert before["verified_steps"]==["step1"]
    b=chats.create(chats.get(a)["project_id"])["id"]
    other=svc.read(b)
    deleted=svc.lifecycle(a,before["revision"],"delete",user_confirmed=True)
    assert deleted["state"]=="deleted"
    assert not svc.list_supervisors()
    with pytest.raises(ValueError):
        svc.lifecycle(a,deleted["revision"],"restore")
    with pytest.raises(Conflict):
        svc.lifecycle(a,before["revision"],"restore",user_confirmed=True)
    restored=svc.lifecycle(a,deleted["revision"],"restore",user_confirmed=True)
    assert restored["revision"]==deleted["revision"]+1
    assert restored["state"]=="paused" and restored["reason"]=="user_restored"
    for field in ("chat_id","task_id","plan_version","verified_steps","missing_criteria","total_feedback","last_feedback_receipt"):
        assert restored.get(field)==deleted.get(field),field
    assert svc.plan(restored)==svc.plan(before)
    assert not any(restored.get(k) for k in ("enabled","automatic_feedback","automatic_review","feedback_url","recommend_send","pending_feedback"))
    assert svc.active()==[] and svc.read(b)==other
    assert svc.list_supervisors()[0]["chat_id"]==a
    assert Supervisor(Store(store.path)).read(a)==restored
    with pytest.raises(Conflict):
        svc.lifecycle(a,restored["revision"],"restore",user_confirmed=True)
    resumed=svc.lifecycle(a,restored["revision"],"resume",user_confirmed=True)
    assert resumed["enabled"] and not resumed["automatic_feedback"]
    assert svc.evaluate(a)["verified_steps"]==["step1"]

def test_cancelled_is_not_restore_eligible(tmp_path):
    store,chats,a,log,svc,*_=setup(tmp_path)
    deleted=svc.lifecycle(a,svc.read(a)["revision"],"cancel",user_confirmed=True)
    with pytest.raises(Conflict):
        svc.lifecycle(a,deleted["revision"],"restore",user_confirmed=True)

def test_mcp_and_api_restore_same_record(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    store,chats,a,log,svc,*_=setup(tmp_path)
    deleted=svc.lifecycle(a,svc.read(a)["revision"],"delete",user_confirmed=True)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc,transcript=log),raising=False)
    async def local(path,data=None,**kwargs):
        assert path=="/api/chats/"+a+"/supervision/lifecycle"
        return await module.execution_supervision_lifecycle(a,module.SupervisorLifecycleChange(**data))
    monkeypatch.setattr(gateway,"local",local)
    result=asyncio.run(gateway.execution_supervisor_lifecycle(a,deleted["revision"],"restore",True))
    assert result["state"]["state"]=="paused"
    assert result["state"]["task_id"]==deleted["task_id"]
    assert not result["state"]["automatic_feedback"]
