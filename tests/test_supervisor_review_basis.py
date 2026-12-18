"""Regression of active-work review admission without loosening effects gates."""
import asyncio
import importlib
import json
from types import SimpleNamespace

import pytest

from hub.agent_runtime_v2.supervisor_advisor import basis, local_review_token, review_plan
from hub.store import Conflict
from test_supervisor_service import setup, reviewed


def active(tmp_path):
    store,chats,chat,_,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    running=chats.submit(chat,"Second fixture read","inspect","review-basis-b")
    store.update(running["id"],state="running")
    state=svc.evaluate(chat)
    assert state["review_context"]["advisory"]["classification"]=="working"
    snapshot,_,_,digest=basis(svc,chat)
    return store,chat,svc,running,state,local_review_token(snapshot,digest)


def test_active_local_review_survives_presentation_revision_and_stays_advisory(tmp_path,monkeypatch):
    store,chat,svc,running,state,token=active(tmp_path)
    newer=svc._save(state,guidance="Display-only update")
    monkeypatch.setattr("hub.model_settings.load_settings",lambda:SimpleNamespace(inference_enabled=True))
    calls=[]
    async def infer(messages,catalog,**kwargs):
        assert not catalog and kwargs["task_id"] is None
        calls.append(messages)
        return ({"content":json.dumps(dict(classification="incomplete",
            explanation="One recorded step; next step remains active.",
            next_step_id="step2",evidence_action_ids=[]))},{"model":"fixture-model"})
    engine=SimpleNamespace(supervisor_review_lock=asyncio.Lock(),chat=infer)
    result=asyncio.run(review_plan(engine,svc,chat,state["revision"],expected_basis=token))
    assert result["revision"]>newer["revision"] and len(calls)==1
    assert result["review"]["next_step_id"]=="" and result["advisory_only"]
    assert store.get(running["id"])["state"]=="running"
    assert svc.read(chat)["enabled"] and svc.read(chat)["verified_steps"]==["step1"]
    again=asyncio.run(review_plan(engine,svc,chat,state["revision"],expected_basis=token))
    assert again["reused_existing_review"] and len(calls)==1


@pytest.mark.parametrize("change",["task","paused","profile","provider"])
def test_basis_does_not_accept_material_changes(tmp_path,change):
    store,chat,svc,running,state,token=active(tmp_path)
    if change=="task":
        store.update(running["id"],state="verifying")
    elif change=="paused":
        svc._save(state,enabled=False)
    elif change=="profile":
        svc._save(state,review_role_prompt="Changed guidance")
    else:
        svc._save(state,review_provider="chatgpt")
    with pytest.raises(Conflict):
        asyncio.run(review_plan(None,svc,chat,state["revision"],expected_basis=token))


def test_pending_action_still_blocks_model(tmp_path,monkeypatch):
    store,chat,svc,running,state,_=active(tmp_path)
    store.begin_action(running["id"],"run_shell",{"command":"existing effect"})
    state=svc.evaluate(chat)
    snapshot,_,_,digest=basis(svc,chat)
    token=local_review_token(snapshot,digest)
    monkeypatch.setattr("hub.model_settings.load_settings",lambda:SimpleNamespace(inference_enabled=True))
    engine=SimpleNamespace(supervisor_review_lock=asyncio.Lock())
    result=asyncio.run(review_plan(engine,svc,chat,state["revision"],expected_basis=token))
    assert result["review"]["classification"]=="blocked"
    assert result["review"]["next_step_id"]=="" and result["advisory_only"]
    assert not svc.read(chat).get("semantic_review")


def test_gateway_passes_exact_local_review_basis(monkeypatch):
    gateway=importlib.import_module("hub.mcp_gateway")
    async def local(path,data=None,timeout=15):
        assert path.endswith("/review-now")
        assert data=={"expected_revision":7,"expected_basis":"a"*64}
        assert timeout==80
        return {"advisory_only":True}
    monkeypatch.setattr(gateway,"local",local)
    assert asyncio.run(gateway.execution_supervisor_review_now("b"*32,7,"a"*64))["advisory_only"]
