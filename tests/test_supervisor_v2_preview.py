"""Supplementary V2 preview regressions; original acceptance tests remain unchanged."""
import asyncio
import json
from types import SimpleNamespace

import pytest

from hub.store import Store, Conflict
from hub.conversations import Conversations
from hub.bridge_transcript import BridgeTranscript, mcp_conversation_url
from hub.agent_runtime_v2.supervisor_service import Supervisor
from hub.chatgpt_bridge import ChatGPTBridge
from test_supervisor_service import setup, reviewed
from test_mcp_feedback_binding import URL


@pytest.mark.parametrize("url",["https://chatgpt.com/c/chosen","https://chatgpt.com/g/g-p-fixture/c/chosen"])
def test_v2_saved_binding_restores_only_same_conversation(tmp_path,url):
 async def run():
  binding=tmp_path/'binding.json';first=ChatGPTBridge(binding);first.save_binding(url)
  second=ChatGPTBridge(binding)
  async def tabs():return {'tabs':[{'id':'different','url':'https://chatgpt.com/c/unrelated','title':'Other'}]}
  opened=[]
  async def new_tab(url):opened.append(url)
  second.browser=SimpleNamespace(tabs=tabs,new_tab=new_tab)
  result=await second.connect()
  assert not result['connected'] and not second.tab_id
  assert opened==[url]
  await second.connect()
  assert len(opened)==1  # polling must not create a tab storm
 asyncio.run(run())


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


def test_chatgpt_independent_review_exchange(tmp_path,monkeypatch):
    import hub.app as module
    import hub.mcp_gateway as gateway
    from hub.agent_runtime_v2.supervisor_chatgpt import import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(
        transcript=log,supervisor=svc),raising=False)

    async def local(path,data=None,**kwargs):
        if path.endswith("/provider"):
            return await module.execution_supervision_provider(chat,module.SupervisorProviderSettings(**data))
        if path.endswith("/external-preview"):
            return await module.execution_supervision_external_preview(chat,module.ExecutionSupervisionReview(**data))
        if path.endswith("/external-import"):
            return await module.execution_supervision_external_import(chat,module.SupervisorExternalReply(**data))
        if path.endswith("/supervision"):
            return await module.execution_supervision_status(chat)
        raise AssertionError(path)

    monkeypatch.setattr(gateway,"local",local)

    async def check():
        view=await gateway.execution_supervisor_provider(chat,state["revision"],"chatgpt","Focus on incomplete work")
        assert view["state"]["review_provider"]=="chatgpt"
        assert view["state"]["automatic_review"] is False
        assert not view["state"]["automatic_feedback"]
        assert Supervisor(Store(store.path)).read(chat)["review_provider"]=="chatgpt"
        with pytest.raises(ValueError):
            svc.configure(chat,view["state"]["revision"],automatic_review=True)
        preview=await gateway.execution_supervisor_external_preview(chat,view["state"]["revision"])
        assert not preview["remote_sent"] and preview["advisory_only"]
        assert "Focus on incomplete work" in preview["prompt"]
        assert "Review evidence:" in preview["prompt"]
        assert svc.read(chat)["verified_steps"]==["step1"]
        same=await gateway.execution_supervisor_external_preview(chat,preview["revision"])
        assert same["review_id"]==preview["review_id"]
        reply=json.dumps({"review_id":preview["review_id"],
            "context_digest":preview["context_digest"],
            "review":{"classification":"incomplete","explanation":"The second effect is missing.",
                      "next_step_id":"step2","evidence_action_ids":["not-a-recorded-action"]}})
        with pytest.raises(ValueError):
            import_exchange(svc,chat,same["revision"],reply,False)
        result=await gateway.execution_supervisor_external_import(chat,same["revision"],reply,True)
        assert result["current"] and result["advisory_only"] and not result["remote_sent"]
        assert result["review"]["provider"]=="chatgpt"
        assert result["review"]["source"]=="user_supplied_external_review"
        assert result["review"]["evidence_action_ids"]==[]
        assert result["review"]["next_step_id"]=="step2"
        persisted=await gateway.execution_supervisor_status(chat)
        assert persisted["semantic_review"]["current"]
        assert persisted["state"]["verified_steps"]==["step1"]
        assert persisted["state"]["enabled"]
        assert len(persisted["state"]["external_review_history"])==1
        assert persisted["state"]["external_review_pending"] is None
        with pytest.raises(Conflict):
            import_exchange(svc,chat,persisted["state"]["revision"],reply,True)
        paused=svc.configure(chat,persisted["state"]["revision"],enabled=False)
        with pytest.raises(Conflict):
            await gateway.execution_supervisor_external_preview(chat,paused["revision"])

    asyncio.run(check())


def test_chatgpt_external_review_stale_evidence_rejected(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import configure_provider,prepare_exchange,import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,chat,state["revision"])
    reply=json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],
        "review":{"classification":"incomplete","explanation":"Second step pending"}})
    log.append(chat,"user","user_to_chatgpt","New information in the same objective")
    state=svc.read(chat)
    with pytest.raises(Conflict):
        import_exchange(svc,chat,state["revision"],reply,True)
    assert not svc.read(chat).get("semantic_review")


def test_openai_advisory_api_review(tmp_path,monkeypatch):
    import hub.agent_runtime_v2.supervisor_chatgpt as external
    import httpx

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=external.configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=external.prepare_exchange(svc,chat,state["revision"])
    monkeypatch.setenv("OPENAI_API_KEY","fixture-only-not-a-real-key")
    requests=[]
    mode=["success"]

    class Client:
        def __init__(self,**kwargs):
            assert kwargs["follow_redirects"] is False
            assert kwargs["trust_env"] is False
        async def __aenter__(self):
            return self
        async def __aexit__(self,*args):
            return False
        async def post(self,url,**kwargs):
            assert url=="https://api.openai.com/v1/responses"
            assert kwargs["headers"]["Authorization"]=="Bearer fixture-only-not-a-real-key"
            payload=kwargs["json"]
            assert payload["tools"]==[] and payload["store"] is False
            assert payload["text"]["format"]["strict"] is True
            assert payload["max_output_tokens"]==2048
            assert preview["prompt"] in payload["input"]
            requests.append(payload)
            content={"type":"output_text","text":json.dumps({
                "classification":"incomplete","explanation":"Second step remains",
                "next_step_id":"step2","evidence_action_ids":[]})}
            if mode[0]=="refusal":
                content={"type":"refusal","refusal":"declined"}
            return httpx.Response(200,json={"status":"completed","output":[
                {"type":"message","content":[content]}]})

    monkeypatch.setattr(httpx,"AsyncClient",Client)

    async def check():
        args=(svc,chat,preview["revision"],preview["review_id"],
              preview["context_digest"],"gpt-4.1-mini")
        with pytest.raises(ValueError):
            await external.run_api_review(*args,False)
        assert not requests
        mode[0]="refusal"
        with pytest.raises(Conflict):
            await external.request_openai_review(preview["prompt"],"gpt-4.1-mini","fixture-only-not-a-real-key")
        assert len(requests)==1
        mode[0]="success"
        result=await external.run_api_review(*args,True)
        assert result["review"]["source"]=="openai_api_review"
        assert result["advisory_only"] and result["remote_sent"]
        assert len(requests)==2
        saved=svc.read(chat)
        assert saved["external_api_attempt"]["status"]=="received"
        assert saved["verified_steps"]==["step1"] and saved["enabled"]
        assert not saved["automatic_feedback"]
        with pytest.raises(Conflict):
            await external.run_api_review(svc,chat,saved["revision"],preview["review_id"],
                preview["context_digest"],"gpt-4.1-mini",True)
        assert len(requests)==2

    asyncio.run(check())


def test_chatgpt_preview_observed_latest_reply_and_activity(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import configure_provider,prepare_exchange,import_exchange

    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    log.append(chat,"user","user_to_chatgpt","Continue the existing goal")
    log.append(chat,"chatgpt","chatgpt_to_agent","The first effect passed; second remains")
    state=svc.evaluate(chat)
    state=configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,chat,state["revision"])
    packet=json.loads(preview["prompt"].split("Review evidence: ",1)[1])
    assert packet["reply_review"]["excerpt"]=="The first effect passed; second remains"
    assert packet["reply_review"]["source"]=="mirrored_mcp_correspondence"
    assert packet["reply_review"]["automatic_send_eligible"] is False
    assert packet["local_activity"]["remote_generation"]=="unknown"
    assert "idle_threshold_reached" not in packet["local_activity"]
    assert "excerpt" in preview["disclosure_notice"]
    assert not preview["remote_sent"]
    reply=json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],
        "review":{"classification":"incomplete","explanation":"Second effect missing"}})
    log.append(chat,"user","user_to_chatgpt","A further user message")
    with pytest.raises(Conflict):
        import_exchange(svc,chat,svc.read(chat)["revision"],reply,True)
    newer=prepare_exchange(svc,chat,svc.read(chat)["revision"])
    newer_packet=json.loads(newer["prompt"].split("Review evidence: ",1)[1])
    assert not newer_packet.get("reply_review")
    assert newer["context_digest"]!=preview["context_digest"]
