"""Regression for the installed review-now route's missing import."""
import asyncio
import importlib
from types import SimpleNamespace
from test_supervisor_service import setup


def test_review_now_calls_existing_local_review(tmp_path,monkeypatch):
    store,_,chat,_,svc,_,_,state,_=setup(tmp_path)
    module=importlib.import_module("hub.app")
    advisor=importlib.import_module("hub.agent_runtime_v2.supervisor_advisor")
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc),raising=False)
    calls=[]
    async def review(engine,service,chat_id,revision):
        calls.append((service,chat_id,revision))
        return {"advisory_only":True,"fixture_route_reached":True}
    monkeypatch.setattr(advisor,"review_plan",review)
    result=asyncio.run(module.execution_supervision_review_now(
        chat,module.ExecutionSupervisionReview(expected_revision=state["revision"])))
    assert result=={"advisory_only":True,"fixture_route_reached":True}
    assert calls==[(svc,chat,state["revision"])]
