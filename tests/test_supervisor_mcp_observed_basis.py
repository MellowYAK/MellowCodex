"""MCP cached-schema compatibility keeps the actual observed evidence boundary."""
import asyncio
import importlib

import pytest

@pytest.mark.parametrize("case",["same","explicit","other_grant","other_revision","expired","ambiguous","external","conflict"])
def test_review_now_uses_only_same_connector_observation(monkeypatch,case):
    g=importlib.import_module("hub.mcp_gateway")
    chat="a"*32
    fp=["b"*64]
    clock=[100.0]
    observed=["c"*64]
    calls=[]
    monkeypatch.setattr(g,"_local_review_observations",{})
    monkeypatch.setattr(g,"get_access_token",lambda:object())
    monkeypatch.setattr(g.auth,"authenticated_connector_fingerprint",lambda _:fp[0])
    monkeypatch.setattr(g.time,"monotonic",lambda:clock[0])
    async def local(path,data=None,timeout=15):
        calls.append((path,data,timeout))
        if path.endswith("/review-now"):
            if case=="conflict":raise g.LocalStateConflict("Evidence or execution boundary changed while reviewing; stale result discarded")
            return {"current":True,"review":{"classification":"incomplete"}}
        return {"state":{"revision":7,"enabled":True,"review_provider":"chatgpt" if case=="external" else "local"},
                "local_review_basis":observed[0]}
    monkeypatch.setattr(g,"local",local)
    async def run():
        await g.execution_supervisor_status(chat)
        if case=="other_grant":fp[0]="d"*64
        if case=="expired":clock[0]+=121
        if case=="ambiguous":
            observed[0]="e"*64
            await g.execution_supervisor_status(chat)
        revision=8 if case=="other_revision" else 7
        supplied="f"*64 if case=="explicit" else None
        return await g.execution_supervisor_review_now(chat,revision,supplied)
    r=asyncio.run(run())
    review_calls=[(data,timeout) for path,data,timeout in calls if path.endswith("/review-now")]
    expected={"expected_revision":8 if case=="other_revision" else 7}
    if case in ("same","conflict"):expected["expected_basis"]="c"*64
    if case=="explicit":expected["expected_basis"]="f"*64
    assert review_calls==[(expected,80)]
    assert r["review_admission"]["expected_basis"]==expected.get("expected_basis")
    assert r["review_admission"]["basis_source"]==("explicit" if case=="explicit" else "observed_status" if case in ("same","conflict") else "strict_revision")
    if case=="conflict":
        assert r["state"]=="revision_conflict" and not r["retry_performed"]
        assert "stale result discarded" in r["conflict_reason"]
