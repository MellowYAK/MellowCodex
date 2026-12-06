"""Integrated route wiring and owner UI gate, not a remote connection test."""
import asyncio
import importlib
from types import SimpleNamespace
import pytest
from hub.store import Conflict
from test_supervisor_v2_s1_return import prepared, reply


def test_integrated_return_and_owner_gate(tmp_path,monkeypatch):
    module=importlib.import_module("hub.app")
    gateway=importlib.import_module("hub.mcp_gateway")
    svc,chat,log,preview,grant=prepared(tmp_path)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(supervisor=svc),raising=False)
    async def local(path,data=None,**kwargs):
        assert path.endswith("/external-mcp-submit")
        return await module.execution_supervision_external_mcp_submit(
            chat,module.SupervisorMCPReturn(**data))
    monkeypatch.setattr(gateway,"local",local)
    result=asyncio.run(gateway.execution_supervisor_external_mcp_submit(
        chat,preview["review_id"],preview["context_digest"],reply(preview)))
    assert result["state"]=="awaiting_human_confirmation"
    body=module.SupervisorMCPConfirm(expected_revision=result["revision"],
        submission_id=result["submission_id"],user_confirmed=True)
    origin=next(iter(module.ALLOWED_ORIGINS))
    # Fixture cookie only: never emit or inspect a live credential.
    monkeypatch.setattr(module,"TOKEN","fixture-ui-token")
    reviewer=SimpleNamespace(headers={"x-hub-key":"fixture-ui-token","origin":origin},cookies={})
    with pytest.raises(Conflict):
        asyncio.run(module.execution_supervision_external_mcp_confirm(chat,body,reviewer))
    owner=SimpleNamespace(headers={"origin":origin},cookies={"hub_session":"fixture-ui-token"})
    accepted=asyncio.run(module.execution_supervision_external_mcp_confirm(chat,body,owner))
    assert accepted["review"]["source"]=="approved_mcp_handoff"
    from hub.agent_runtime_v2.supervisor_advisor import confirmed_external_annotation
    projection=confirmed_external_annotation(svc,chat,accepted["revision"],inspection=True)
    assert projection and projection["current"]
    assert not accepted["remote_sent"]
