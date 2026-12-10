"""Stage 18: authenticated correlation and stable historical evidence."""
import asyncio
import json
from types import SimpleNamespace

import pytest
from mcp_types import RequestParamsMeta
from hub import mcp_gateway as gateway
from hub.store import Store,Conflict
from hub.conversations import Conversations
from hub.bridge_transcript import BridgeTranscript
from hub.agent_runtime_v2.supervisor_service import Supervisor
from hub.agent_runtime_v2 import supervisor_simple as simple
from hub.agent_runtime_v2.supervisor_sessions import session_status
from hub.text_files import read_page
from test_supervisor_stage5_monitoring import isolated_owner_policy


def context(session="test-session",subject="test-subject"):
    meta=RequestParamsMeta({"openai/session":session,"openai/subject":subject,
                            "authorization":"not-a-correlation-field"})
    return SimpleNamespace(request_context=SimpleNamespace(meta=meta))


def test_session_scope_is_auth_grant_subject_and_session(monkeypatch):
    monkeypatch.setattr(gateway,"get_access_token",lambda:object())
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda access:"connector-a")
    first=gateway._mcp_session_key(context())
    assert len(first)==64 and gateway._mcp_session_key(context())==first
    assert gateway._mcp_session_key(context(session="different"))!=first
    assert gateway._mcp_session_key(context(subject="different"))!=first
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda access:"connector-b")
    assert gateway._mcp_session_key(context())!=first
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda access:None)
    assert gateway._mcp_session_key(context()) is None
    assert gateway._mcp_session_key(None) is None


def test_existing_chat_recovery_and_collision_fences(tmp_path):
    store=Store(tmp_path/"correlation.sqlite3");chats=Conversations(store)
    log=BridgeTranscript(store)
    project=chats.project(str(tmp_path))["id"]
    (tmp_path/"other").mkdir()
    other=chats.project(str(tmp_path/"other"))["id"]
    old=chats.create(project,conversation_key="chatgpt:legacy")["id"]
    foreign=chats.create(project,conversation_key="chatgpt:foreign")["id"]
    key="a"*64
    assert chats.create(project,conversation_key="chatgpt:legacy",mcp_session_key=key)["id"]==old
    assert chats.create(project,mcp_session_key=key)["id"]==old
    assert chats.create(project,conversation_key="chatgpt:new-key",mcp_session_key=key)["id"]==old
    with store.connect() as db:
        assert db.execute("SELECT COUNT(*) FROM external_chat_bindings WHERE chat_id=?",(old,)).fetchone()[0]==1
        assert db.execute("SELECT 1 FROM external_chat_bindings WHERE conversation_key='chatgpt:new-key'").fetchone() is None
    with pytest.raises(Conflict):chats.create(project,conversation_key="chatgpt:foreign",mcp_session_key=key)
    with pytest.raises(Conflict):chats.create(project,conversation_key="chatgpt:legacy",mcp_session_key="b"*64)
    with pytest.raises(Conflict):chats.create(other,mcp_session_key=key)
    url="https://chatgpt.com/c/stage18-fixture-foreign"
    log.bind_mcp_url(foreign,url)
    with pytest.raises(Conflict):chats.create(project,mcp_session_key=key,mcp_url=url)
    assert log.remote(old) is None
    reopened=Conversations(Store(store.path))
    assert reopened.create(project,mcp_session_key=key)["id"]==old
    assert log.identity_status(old)["mcp_session_correlated"]
    assert not log.identity_status(old)["verified"]
    assert not log.identity_status(old)["authorization_granted"]
    fresh=chats.create(project,mcp_session_key="c"*64)["id"]
    assert chats.create(project,mcp_session_key="c"*64)["id"]==fresh and fresh!=old


def test_gateway_and_real_message_endpoint_recover_without_key(tmp_path,monkeypatch):
    import hub.app as module
    store=Store(tmp_path/"endpoint.sqlite3");chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    log=BridgeTranscript(store);svc=Supervisor(store)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=log,state={},supervisor=svc),raising=False)
    monkeypatch.setattr(gateway,"get_access_token",lambda:object())
    monkeypatch.setattr(gateway.auth,"authenticated_connector_fingerprint",lambda access:"connector-a")
    async def local(path,data=None,**kw):
        assert path=="/api/mcp/conversation-message"
        assert "mcp_session_key" in data
        assert "test-session" not in json.dumps(data) and "test-subject" not in json.dumps(data)
        return await module.mcp_conversation_message(module.MCPConversationMessage(**data))
    monkeypatch.setattr(gateway,"local",local)
    ctx=context()
    first=asyncio.run(gateway.sync_conversation_message(project,"chatgpt:existing","initial","Goal",ctx=ctx))
    second=asyncio.run(gateway.sync_conversation_message(project,None,"recovered","Second",ctx=ctx))
    assert first["chat_id"]==second["chat_id"]
    assert second["mcp_session_correlation"]=={"metadata_received":True,"bound":True,"current_request_matched":True,"canonical_url_available":False,"authorization_granted":False}
    assert second["conversation_url"] is None
    assert not second["conversation_identity"]["verified"]
    url="https://chatgpt.com/c/stage18-fixture-known"
    third=asyncio.run(gateway.sync_conversation_message(project,None,"observed","Actual client locator",conversation_url=url,ctx=ctx))
    fourth=asyncio.run(gateway.sync_conversation_message(project,None,"saved","Same session",ctx=ctx))
    assert third["chat_id"]==fourth["chat_id"]==first["chat_id"]
    assert fourth["conversation_url"]==url and fourth["mcp_session_correlation"]["canonical_url_available"]
    assert not fourth["conversation_identity"]["authorization_granted"]
    assert len(chats.inventory()["chats"])==1


def test_completed_simple_evidence_survives_later_tasks(tmp_path):
    store=Store(tmp_path/"history.sqlite3");chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project,conversation_key="chatgpt:fixture-history",mcp_session_key="d"*64)["id"]
    log=BridgeTranscript(store);log.configure(chat,transport="mcp")
    svc=Supervisor(store)
    path=tmp_path/"result.txt";path.write_text("EXACT",encoding="utf-8")
    goal="Verify independent readback"
    log.append(chat,"user","user_to_chatgpt",goal,key="mcp-message:original")
    request=log.list(chat)[0]["id"]
    anchor=chats.submit(chat,goal,"inspect","stage18-anchor")
    state=svc.provision(chat,request_message_id=request,anchor_task_id=anchor["id"],
        supervision_mode="simple",user_confirmed=True,
        deliverables=[str(path)+" exists and exact text is EXACT; independently read from disk."])
    store.update(anchor["id"],state="done")
    task=chats.submit(chat,"Read exact file","inspect","stage18-read")
    action=store.begin_action(task["id"],"read_file",{"path":str(path)})
    store.end_action(action,read_page(path))
    store.event(task["id"],"verification",{"checks":[{"passed":True}],"attempt_action_ids":[action]})
    store.update(task["id"],state="done")
    store.event(task["id"],"review_decision",{"decision":"approve"})
    report=simple.contract(state)["example"]
    report["mission_status"].update(status="mission_done",completed=["deliverable-1"],remaining=[],evidence_action_ids=[action])
    log.append(chat,"chatgpt","chatgpt_to_agent",json.dumps(report),key="mcp-message:final")
    state=simple.ingest_mcp(svc,chat,"final","original")
    assert simple.projection(svc,state)["goal_verified"]
    done=svc.evaluate(chat)
    assert done["state"]=="done"
    for i in range(13):
        later=chats.submit(chat,"Later independent work "+str(i),"inspect","stage18-later-"+str(i))
        store.update(later["id"],state="done")
    assert action not in {a["id"] for a in svc.recent_objective_actions(done,svc.tasks(chat))}
    current=session_status(svc,chat)
    assert current["lifecycle_state"]=="done"
    assert current["worker_mcp_session_correlated"]
    assert not current["worker_received_url_verified"] and current["worker_received_url"] is None
    assert current["simple"]["goal_verified"]
    assert current["simple"]["reported_evidence_ids"]==[action]
    assert not current["simple"]["unmatched_evidence_ids"]
    assert not current["automatic_status_requests"] and not current["automatic_continuation"]
