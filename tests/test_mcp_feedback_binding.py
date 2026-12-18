"""Exact MCP conversation binding: existing transcript, no browser dispatch."""
import asyncio
from types import SimpleNamespace

import pytest
from hub.bridge_transcript import BridgeTranscript, mcp_conversation_url
from hub.conversations import Conversations
from hub.store import Store, Conflict
from hub.agent_runtime_v2.supervisor_service import Supervisor

URL="https://chatgpt.com/c/actual-test-conversation"

def test_actual_url_not_opaque_id():
    assert mcp_conversation_url("chatgpt:"+URL)==URL
    assert mcp_conversation_url("chatgpt:opaque-generated-key")==None
    assert mcp_conversation_url("chatgpt:opaque",URL)==URL

@pytest.mark.parametrize("url",["http://chatgpt.com/c/x","https://evil.example/c/x",
    "https://chatgpt.com/c/x?secret=a","https://chatgpt.com/c/x#secret",
    "https://chatgpt.com/c/x/extra","https://chatgpt.com@evil.example/c/x"])
def test_bad_url_rejected(url):
    with pytest.raises(ValueError):mcp_conversation_url("opaque",url)

def test_binding_reopen_preserves_mcp_and_does_not_steal(tmp_path):
    store=Store(tmp_path/"db.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    a=chats.create(project)["id"];b=chats.create(project)["id"]
    transcript=BridgeTranscript(store)
    transcript.configure(a,"mcp",True)
    assert transcript.bind_mcp_url(a,URL)["transport"]=="mcp"
    assert transcript.bind_mcp_url(a,URL)["favorite"]
    with pytest.raises(ValueError):transcript.bind_mcp_url(b,URL)
    with pytest.raises(ValueError):transcript.bind_mcp_url(a,URL+"-other")
    reopened=BridgeTranscript(Store(store.path))
    assert reopened.remote(a)==URL and reopened.remote(b) is None

def test_sync_real_endpoint_and_gateway_binding(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    store=Store(tmp_path/"api.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    transcript=BridgeTranscript(store)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=transcript,state={},supervisor=Supervisor(store)),raising=False)
    async def local(path,data=None,**kw):
        assert path=="/api/mcp/conversation-message"
        return await module.mcp_conversation_message(module.MCPConversationMessage(**data))
    monkeypatch.setattr(gateway,"local",local)
    first=asyncio.run(gateway.sync_conversation_message(project,"chatgpt:test-opaque","msg-1","Original goal",conversation_url=URL))
    assert first["conversation_url"]==URL
    assert first["feedback_connection"]=="url_saved_not_connected"
    second=asyncio.run(gateway.sync_conversation_message(project,"chatgpt:test-opaque","msg-2","Reply",speaker="chatgpt"))
    assert second["chat_id"]==first["chat_id"] and second["conversation_url"]==URL
    before=len(chats.inventory()["chats"])
    with pytest.raises(Conflict):
        asyncio.run(gateway.sync_conversation_message(project,"chatgpt:another-key","msg-3","Different goal",conversation_url=URL))
    assert len(chats.inventory()["chats"])==before
    assert transcript.connection(first["chat_id"])["transport"]=="mcp"
    assert len(transcript.list(first["chat_id"]))==2

def test_opaque_key_no_guessed_url(tmp_path,monkeypatch):
    import hub.app as module
    store=Store(tmp_path/"opaque.sqlite3")
    project=Conversations(store).project(str(tmp_path))["id"]
    transcript=BridgeTranscript(store)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=transcript,state={},supervisor=Supervisor(store)),raising=False)
    result=asyncio.run(module.mcp_conversation_message(module.MCPConversationMessage(
        project_id=project,conversation_key="chatgpt:opaque-key",message_id="m1",text="Goal",speaker="user")))
    assert result["conversation_url"] is None
    assert result["feedback_connection"]=="url_required"
