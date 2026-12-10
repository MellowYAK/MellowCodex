"""Stage 16 independent readback and exact identity regressions."""
from test_supervisor_stage5_monitoring import isolated_owner_policy


def test_simple_stage16_reviewed_child_readbacks(tmp_path,monkeypatch):
    import json
    from hub.store import Store
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2 import supervisor_simple as simple
    from hub.text_files import read_page

    store=Store(tmp_path/"stage16.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project)["id"]
    foreign=chats.create(project)["id"]
    log=BridgeTranscript(store)
    desktop=tmp_path/"Desktop";desktop.mkdir()
    documents=tmp_path/"Documents";documents.mkdir()
    a=desktop/"result.txt";a.write_text("TASK_A_COMPLETED",encoding="utf-8")
    b=documents/"result.json";b.write_text('{"task":"B","status":"completed"}',encoding="utf-8")
    monkeypatch.setattr(simple,"_known_folder",lambda name:str(tmp_path/name))
    def readback(owner,path,key,approved=True,alter=None):
        task=chats.submit(owner,"Read "+key,"inspect",key)
        action=store.begin_action(task["id"],"read_file",{"path":str(path)})
        result=read_page(path)
        if alter:result.update(alter)
        store.end_action(action,result)
        store.event(task["id"],"verification",{"checks":[{"passed":True}],"attempt_action_ids":[action]})
        store.update(task["id"],state="done")
        if approved:store.event(task["id"],"review_decision",{"decision":"approve"})
        return action
    old=readback(chat,a,"stage16-stale")
    goal="Independently verify two exact file outputs"
    log.append(chat,"user","user_to_chatgpt",goal,key="mcp-message:original")
    request=log.list(chat)[0]["id"]
    anchor=chats.submit(chat,goal,"inspect","stage16-anchor")
    svc=Supervisor(store)
    state=svc.provision(chat,request_message_id=request,anchor_task_id=anchor["id"],
        supervision_mode="simple",user_confirmed=True,deliverables=[
        r"A: Desktop\result.txt exists and exact text is TASK_A_COMPLETED; independently read from disk.",
        r"B: Documents\result.json exists and parses as JSON with task=B and status=completed; independently read from disk."])
    store.update(anchor["id"],state="done")
    foreign_id=readback(foreign,b,"stage16-foreign")
    incomplete=readback(chat,b,"stage16-incomplete",alter={"next_offset":1})
    unapproved=readback(chat,b,"stage16-unapproved",approved=False)
    aid=readback(chat,a,"stage16-a")
    report=simple.contract(state)["example"]
    report["mission_status"].update(status="mission_done",completed=["deliverable-1","deliverable-2"],
        remaining=[],evidence_action_ids=[old,foreign_id,incomplete,unapproved,aid])
    log.append(chat,"chatgpt","chatgpt_to_agent",json.dumps(report),key="mcp-message:partial")
    state=simple.ingest_mcp(svc,chat,"partial","original")
    data=simple.projection(svc,state)
    assert set(data["unmatched_evidence_ids"])=={old,foreign_id}
    assert data["local_readback_evidence"]=={"deliverable-1":aid}
    assert not data["goal_verified"] and svc.evaluate(chat)["enabled"]
    bid=readback(chat,b,"stage16-b")
    report["mission_status"]["evidence_action_ids"]=[aid,bid]
    log.append(chat,"chatgpt","chatgpt_to_agent",json.dumps(report),key="mcp-message:complete")
    state=simple.ingest_mcp(svc,chat,"complete","original")
    data=simple.projection(svc,state)
    assert data["local_readback_evidence"]=={"deliverable-1":aid,"deliverable-2":bid}
    assert data["goal_verified"] and not data["unmatched_evidence_ids"]
    # A browser-required mission cannot complete on local proof alone.
    monkeypatch.setattr(svc,"worker_report_required",lambda *args:True)
    assert svc.evaluate(chat)["enabled"]
    monkeypatch.setattr(svc,"worker_report_required",lambda *args:False)
    done=svc.evaluate(chat)
    assert done["state"]=="done" and done["verified_steps"]==["deliverable-1","deliverable-2"]


def test_simple_stage16_exact_identity_projection(tmp_path):
    from hub.store import Store
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2.supervisor_sessions import session_status
    store=Store(tmp_path/"identity16.sqlite3")
    chats=Conversations(store)
    chat=chats.create(chats.project(str(tmp_path))["id"])["id"]
    log=BridgeTranscript(store)
    goal="Check exact identity"
    log.append(chat,"user","user_to_chatgpt",goal,key="mcp-message:original")
    request=log.list(chat)[0]["id"]
    task=chats.submit(chat,goal,"inspect","stage16-identity")
    svc=Supervisor(store)
    saved="https://chatgpt.com/c/actual-target"
    log.bind_mcp_url(chat,saved)
    s=svc.provision(chat,request_message_id=request,anchor_task_id=task["id"],
        supervision_mode="simple",user_confirmed=True)
    assert session_status(svc,chat)["worker_received_url_verified"]
    # A stale locator must never borrow another locator's verified status.
    svc._save(s,simple_received_worker_url="https://chatgpt.com/c/other-target")
    status=session_status(svc,chat)
    assert not status["worker_received_url_verified"]
    assert status["identity_resolution"]=="identity_conflict"
    assert not status["automatic_status_requests"] and not status["automatic_continuation"]
