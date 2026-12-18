"""Informational pull channel, independent of browser delivery and work authority."""
import asyncio
from types import SimpleNamespace
import pytest
from hub.store import Conflict,Store
from hub.agent_runtime_v2.supervisor_service import Supervisor
from test_supervisor_service import setup,reviewed

def test_pull_receipt_is_stable_and_independent(tmp_path):
    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    before=svc.evaluate(chat)
    a=svc.pull_advisory(chat)
    assert a["advisory"]["verified_steps"]==["step1"]
    assert "step2:second" in a["advisory"]["missing_criteria"]
    assert a["advisory_id"]==svc.pull_advisory(chat)["advisory_id"]
    assert not a["remote_sent"] and not a["continuation_authorized"]
    assert svc.read(chat)==before
    received=svc.acknowledge_advisory(chat,a["revision"],a["advisory_id"])
    assert received["acknowledged"] and not received["receipt"]["remote_delivery_verified"]
    assert svc.acknowledge_advisory(chat,received["revision"],a["advisory_id"])==svc.pull_advisory(chat)
    reopened=Supervisor(Store(store.path))
    assert reopened.pull_advisory(chat)["receipt"]==received["receipt"]
    after=reopened.read(chat)
    assert after["total_feedback"]==before["total_feedback"]
    assert after.get("last_feedback_receipt")==before.get("last_feedback_receipt")
    assert not after.get("pending_feedback") and not after["automatic_feedback"]
    other=chats.create(chats.get(chat)["project_id"])["id"]
    assert reopened.pull_advisory(other)["advisory"] is None
    with pytest.raises(Conflict):
        reopened.acknowledge_advisory(other,0,a["advisory_id"])
    paused=reopened.configure(chat,after["revision"],enabled=False)
    assert reopened.pull_advisory(chat)["advisory"] is None
    with pytest.raises(Conflict):
        reopened.acknowledge_advisory(chat,paused["revision"],a["advisory_id"])

def test_stale_and_completed_advisory_not_acknowledged(tmp_path):
    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    a=svc.pull_advisory(chat)
    reviewed(store,anchor,"A")
    fresh=svc.pull_advisory(chat)
    assert fresh["advisory_id"]!=a["advisory_id"]
    with pytest.raises(Conflict):
        svc.acknowledge_advisory(chat,a["revision"],a["advisory_id"])
    assert not svc.read(chat).get("mcp_advisory_receipt")
    second=chats.submit(chat,"Second effect","inspect","fixture-second")
    reviewed(store,second,"B")
    assert svc.pull_advisory(chat)["advisory"] is None
    assert svc.evaluate(chat)["state"]=="done"

def test_mcp_api_pull_and_receipt(tmp_path,monkeypatch):
    import hub.app as app
    import hub.mcp_gateway as gateway
    store,chats,chat,log,svc,*_=setup(tmp_path)
    monkeypatch.setattr(app.app.state,"bridge",SimpleNamespace(supervisor=svc),raising=False)
    async def local(path,data=None,**kwargs):
        if path=="/api/chats/"+chat+"/supervision/advisory":
            return await app.execution_supervision_pull_advisory(chat)
        assert path=="/api/chats/"+chat+"/supervision/advisory/ack"
        return await app.execution_supervision_ack_advisory(chat,app.SupervisorAdvisoryReceipt(**data))
    monkeypatch.setattr(gateway,"local",local)
    grant=["fixture-grant-a"]
    monkeypatch.setattr(gateway,"get_access_token",lambda:None)
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda _:grant[0])
    monkeypatch.setattr(gateway,"_advisory_observations",{})
    with pytest.raises(ValueError):
        asyncio.run(gateway.execution_supervisor_ack_advisory(chat,1,"unobserved"))
    a=asyncio.run(gateway.execution_supervisor_pull_advisory(chat))
    grant[0]="fixture-grant-b"
    with pytest.raises(ValueError):
        asyncio.run(gateway.execution_supervisor_ack_advisory(chat,a["revision"],a["advisory_id"]))
    grant[0]="fixture-grant-a"
    result=asyncio.run(gateway.execution_supervisor_ack_advisory(chat,a["revision"],a["advisory_id"]))
    assert result["acknowledged"] and not result["remote_sent"]
