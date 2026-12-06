"""Exact MCP conversation binding: existing transcript, no browser dispatch."""
import asyncio
from types import SimpleNamespace

import pytest
from hub.bridge_transcript import BridgeTranscript, mcp_conversation_url
from hub.conversations import Conversations
from hub.store import Store, Conflict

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
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=transcript,state={}),raising=False)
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
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=transcript,state={}),raising=False)
    result=asyncio.run(module.mcp_conversation_message(module.MCPConversationMessage(
        project_id=project,conversation_key="chatgpt:opaque-key",message_id="m1",text="Goal",speaker="user")))
    assert result["conversation_url"] is None
    assert result["feedback_connection"]=="url_required"


def test_project_route_automatic_identity_and_alias_protection(tmp_path):
    project_url = "https://chatgpt.com/g/g-p-fixture-project/c/actual-test-conversation"
    assert mcp_conversation_url("chatgpt:" + project_url) == project_url
    assert mcp_conversation_url("chatgpt:" + URL, project_url) == project_url
    with pytest.raises(ValueError):
        mcp_conversation_url("chatgpt:" + URL, project_url + "-other")
    with pytest.raises(ValueError):
        mcp_conversation_url("opaque", project_url + "?secret=x")
    store = Store(tmp_path / "project-route.sqlite3")
    chats = Conversations(store)
    project = chats.project(str(tmp_path))["id"]
    a = chats.create(project)["id"]
    b = chats.create(project)["id"]
    transcript = BridgeTranscript(store)
    transcript.bind_mcp_url(a, project_url)
    assert transcript.local(URL) == a
    assert transcript.bind_mcp_url(a, URL)["url"] == project_url
    with pytest.raises(ValueError):
        transcript.bind_mcp_url(b, URL)
    with pytest.raises(ValueError):
        transcript.configure(b, url=URL)
    assert transcript.remote(b) is None


def test_later_mirrored_reply_and_local_idle_are_advisory(tmp_path):
    from hub.agent_runtime_v2.supervisor_service import Supervisor

    store = Store(tmp_path / "later-reply.sqlite3")
    chats = Conversations(store)
    project = chats.project(str(tmp_path))["id"]
    chat = chats.create(project)["id"]
    other = chats.create(project)["id"]
    transcript = BridgeTranscript(store)
    transcript.append(chat, "user", "user_to_chatgpt", "Original goal")
    original = transcript.list(chat)[0]
    svc = Supervisor(store)
    state = {"chat_id": chat, "request_created": original["created"],
             "request_message_id": original["id"], "idle_seconds": 30}
    transcript.append(chat, "chatgpt", "chatgpt_to_agent", "First reply")
    assert svc.mirrored_reply_review(state)["excerpt"] == "First reply"
    transcript.append(chat, "user", "user_to_chatgpt", "Continue the original goal")
    parent = transcript.list(chat)[-1]
    assert svc.mirrored_reply_review(state) is None
    transcript.append(chat, "chatgpt", "chatgpt_to_agent", "Work is still incomplete")
    transcript.append(other, "chatgpt", "chatgpt_to_agent", "Unrelated reply")
    reply = svc.mirrored_reply_review(state)
    assert reply["request_id"] == parent["id"]
    assert reply["excerpt"] == "Work is still incomplete"
    assert reply["automatic_send_eligible"] is False
    activity = svc.local_activity(state, [], [], now=transcript.list(chat)[-1]["created"]+31)
    assert activity["idle_threshold_reached"] is True
    assert activity["remote_generation"] == "unknown"
    assert svc.action_summary({"id":"x","tool":"run_shell","state":"complete",
                               "result":{"exit_code":1,"output":"private output"}}) == {
        "id":"x","tool":"run_shell","state":"complete",
        "result_recorded":True,"exit_code":1,"reported_failure":True}
    assert transcript.local(None) is None
    assert transcript.local("https://chatgpt.com/") is None


def test_existing_tab_locator_is_explicit_and_revalidated():
    from hub.bridge_transcript import existing_conversation_tabs,selected_conversation_url
    project_url="https://chatgpt.com/g/g-p-fixture/c/project-conversation"
    inventory={"tabs":[{"id":"p","title":"Project","url":project_url},
                       {"id":"home","url":"https://chatgpt.com/"},
                       {"id":"other","url":"https://example.com/c/x"},
                       {"id":"plain","url":"https://chatgpt.com/c/ordinary"}]}
    assert [t["id"] for t in existing_conversation_tabs(inventory)]==["p","plain"]
    assert selected_conversation_url(inventory,"p",project_url)==project_url
    with pytest.raises(ValueError):
        selected_conversation_url(inventory,"p","https://chatgpt.com/c/different")
    with pytest.raises(ValueError):
        selected_conversation_url(inventory,"home","https://chatgpt.com/")
