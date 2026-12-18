"""Stage 17 identity diagnostic: actual SDK metadata model, no identity binding."""
import asyncio
import hashlib
import json
from types import SimpleNamespace

from mcp_types import RequestParamsMeta
from hub import mcp_gateway as gateway


def test_identity_probe_filters_real_sdk_metadata():
    raw_session = "example-anonymous-session"
    meta = RequestParamsMeta({
        "openai/session": raw_session,
        "openai/subject": "private-subject",
        "openai/conversation_url": "https://chatgpt.com/c/private",
        "authorization": "private-token",
        "unexpected": {"private": "private-content"},
    })
    ctx = SimpleNamespace(request_context=SimpleNamespace(meta=meta))
    result = asyncio.run(gateway.mcp_identity_probe(ctx))
    assert result["metadata_available"] and result["request_context_available"]
    assert result["metadata_source"] == "request_context.meta"
    assert result["fields_present"]["openai/session"]
    assert result["fields_present"]["openai/subject"]
    assert result["url_field_present"]
    assert result["session_fingerprint"] == hashlib.sha256(raw_session.encode()).hexdigest()[:32]
    assert not result["identity_bound"] and not result["raw_values_returned"]
    wire = json.dumps(result)
    assert all(value not in wire for value in (raw_session, "private-subject", "private-token", "private-content", "https://chatgpt.com/c/private"))
    assert "authorization" not in wire and "unexpected" not in wire


def test_identity_probe_missing_and_opaque_metadata():
    assert not asyncio.run(gateway.mcp_identity_probe())["metadata_available"]
    ctx = SimpleNamespace(request_context=SimpleNamespace(meta={"openai/session": "opaque"}))
    result = asyncio.run(gateway.mcp_identity_probe(ctx))
    assert result["session_fingerprint"] and not result["url_field_present"]
    ctx.request_context.meta = {"openai/session": {"raw": "invalid"}, "openai/subject": " "}
    result = asyncio.run(gateway.mcp_identity_probe(ctx))
    assert result["metadata_available"] and result["session_fingerprint"] is None
    assert not any(result["fields_present"].values())


def test_cached_client_opt_in_does_not_change_sync_binding(monkeypatch):
    calls = []
    async def fake_local(path, data):
        calls.append((path, data))
        return {"chat_id": "test-chat", "conversation_url": None, "recorded": True}
    monkeypatch.setattr(gateway, "local", fake_local)
    ctx = SimpleNamespace(request_context=SimpleNamespace(meta={"openai/session": "opaque"}))
    project = "a"*32
    normal = asyncio.run(gateway.sync_conversation_message(project, "chatgpt:existing", "normal-message", "visible", ctx=ctx))
    probe = asyncio.run(gateway.sync_conversation_message(project, "chatgpt:existing", "mcp-identity-probe:once", "visible", ctx=ctx))
    assert "mcp_identity_probe" not in normal
    assert probe["mcp_identity_probe"]["fields_present"]["openai/session"]
    assert probe["conversation_url"] is None
    assert calls[0][1]["conversation_key"] == calls[1][1]["conversation_key"]
    assert set(calls[0][1]) == set(calls[1][1])
    assert calls[1][1]["conversation_url"] is None
