"""Stage 6: persistent advisory preferences, exact target, no authority."""
import pytest
from hub.agent_runtime_v2.supervisor_service import Supervisor
from hub.agent_runtime_v2.supervisor_profiles import resolve_target, repeated_candidate_tests
from hub.agent_runtime_v2.supervisor_advisor import basis
from hub.agent_runtime_v2.supervisor_providers import prepare_review_context
from hub.store import Store, Conflict
from test_supervisor_service import setup, URL, reviewed


def test_profiles_persist_and_snapshot_without_authority(tmp_path):
    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    created=svc.profiles.save("my-dev",0,"My dev","Focus on implementation",{"documentation":False},"minimal",True)
    assert created["revision"]==1
    with pytest.raises(Conflict):
        svc.profiles.save("my-dev",0,"Wrong",user_confirmed=True)
    reopened=Supervisor(Store(store.path))
    assert any(t["id"]=="my-dev" for t in reopened.profiles.list())
    old_basis=basis(reopened,chat)[3]
    applied=reopened.apply_profile(chat,state["revision"],template_ids=["loops","my-dev"],
        guidance="No optional dry runs",focus={"scope_review":True},review_provider="chatgpt",user_confirmed=True)
    profile=applied["supervision_profile"]
    assert profile["focus"]["repeated_tests"] and profile["focus"]["scope_review"]
    assert profile["verification_emphasis"]=="minimal"
    assert applied["review_provider"]=="chatgpt" and not applied["automatic_review"]
    assert applied["automatic_feedback"]==state["automatic_feedback"]
    assert not applied.get("pending_feedback")
    assert reopened.plan(applied).model_dump(mode="json")==reopened.plan(state).model_dump(mode="json")
    assert basis(reopened,chat)[3]!=old_basis
    reopened.profiles.save("my-dev",1,"Changed","New",user_confirmed=True)
    assert reopened.read(chat)["supervision_profile"]["templates"][-1]["revision"]==1
    assert reopened.read(chat)["supervision_profile"]["guidance"][-1]=="No optional dry runs"
    reviewed(store,anchor,"A")
    active=reopened.evaluate(chat)
    context=active["review_context"]
    assert context["supervision_profile"]["guidance"][-1]=="No optional dry runs"
    assert prepare_review_context(context,basis(reopened,chat)[3])["supervision_profile"]["verification_emphasis"]=="minimal"
    assert active["verified_steps"]==["step1"]
    paused=reopened.configure(chat,active["revision"],enabled=False)
    updated=reopened.apply_profile(chat,paused["revision"],template_ids=["default"],user_confirmed=True)
    assert updated["state"]=="paused" and not updated["enabled"]
    assert resolve_target(store,URL)["chat_id"]==chat
    with pytest.raises(ValueError): resolve_target(store,"https://chatgpt.com/c/not-linked")
    with pytest.raises(ValueError): reopened.profiles.save("bad",0,"Bad",focus={"automatic_feedback":True},user_confirmed=True)
    with pytest.raises(ValueError): reopened.apply_profile(chat,updated["revision"],user_confirmed=False)
    assert reopened.profiles.delete("my-dev",2,True)["deleted"]


def test_repeated_candidate_test_hint_is_revision_bound():
    def action(i,revision,verified=True):
        return {"id":i,"tool":"candidate_test","state":"complete","args":{"candidate_id":"candidate","revision":revision,"tests":["tests/test_x.py"]},"result":{"verified":verified}}
    assert repeated_candidate_tests([action("a",1),action("b",2)]) is None
    assert repeated_candidate_tests([action("a",1),action("b",1,False)]) is None
    assert repeated_candidate_tests([action("a",1),action("b",1)])["action_ids"]==["a","b"]
