"""Caller interprets the human request; server validates and registers only."""
import asyncio
from types import SimpleNamespace
import pytest
from hub.store import Conflict
from test_supervisor_service_release import setup, reviewed

def proposal():
    criterion=lambda value: {"description":"Exact marker "+value,"tool":"read_file","result_equals":{"content":value}}
    return dict(steps=[{"objective":"Read A","criteria":[criterion("A")]},
                       {"objective":"Read B","criteria":[criterion("B")]}],
                completion=[criterion("B")],constraints=["Read only; no unrelated work"],user_confirmed=True)

def test_register_from_saved_request_without_inference(tmp_path):
    store,chats,chat,log,svc,anchor,_,_,request=setup(tmp_path,start_supervisor=False)
    kwargs=proposal()
    state=svc.register_proposal(chat,request,anchor["id"],**kwargs)
    plan=svc.plan(state)
    assert plan.goal==log.list(chat)[0]["text"]
    assert plan.task_id==anchor["id"] and plan.version==1
    assert plan.steps[1].dependencies==["step-1"]
    assert list(plan.constraints)==kwargs["constraints"]
    assert not state["automatic_feedback"] and not state["automatic_review"]
    assert store.actions(anchor["id"])==[]
    assert svc.register_proposal(chat,request,anchor["id"],**kwargs)==state
    reviewed(store,anchor,"A")
    assert svc.evaluate(chat)["verified_steps"]==["step-1"]

@pytest.mark.parametrize("case",["no_confirmation","wrong_request","other_chat_anchor","generic_success","extra_authority","empty_completion"])
def test_invalid_proposal_has_no_effect(tmp_path,case):
    store,chats,chat,log,svc,anchor,_,_,request=setup(tmp_path,start_supervisor=False)
    args=proposal()
    aid=anchor["id"]
    if case=="no_confirmation":args["user_confirmed"]=False
    elif case=="wrong_request":request="not-a-request"
    elif case=="other_chat_anchor":
        other=chats.create(chats.get(chat)["project_id"])["id"]
        aid=chats.submit(other,"Other","inspect","foreign")["id"]
    elif case=="generic_success":args["steps"][0]["criteria"][0]["result_equals"]={"exit_code":0}
    elif case=="extra_authority":args["steps"][0]["execute"]=True
    elif case=="empty_completion":args["completion"]=[]
    with pytest.raises((Conflict,ValueError,KeyError)):
        svc.register_proposal(chat,request,aid,**args)
    assert svc.read(chat)["revision"]==0
    assert svc.plans.read_current(anchor["id"]) is None

def test_mcp_api_registration(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    store,chats,chat,log,svc,anchor,_,_,request=setup(tmp_path,start_supervisor=False)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc,transcript=log),raising=False)
    async def local(path,data=None,**kwargs):
        assert path=="/api/chats/"+chat+"/supervision/register-proposal"
        return await module.execution_supervision_register_proposal(chat,module.ExecutionSupervisionProposal(**data))
    monkeypatch.setattr(gateway,"local",local)
    result=asyncio.run(gateway.execution_supervisor_register_proposal(chat,request,anchor["id"],**proposal()))
    assert result["state"]["enabled"] and not result["state"]["automatic_feedback"]
    assert result["plan"]["goal"]==log.list(chat)[0]["text"]
