"""Focused integration of independent reviewer + protected owner receipt.

The browser and broker are isolated fakes; native factor verification has its
own compiled regression. No live owner identity or external send is claimed.
"""
import asyncio
import json
import time
from types import SimpleNamespace

import pytest

from hub.agent_runtime_v2 import supervisor_remote_owner as owner
from hub.agent_runtime_v2.supervisor_chatgpt import (
    configure_provider, prepare_exchange, fetch_mcp_handoff, submit_mcp_handoff,
    import_exchange,
)
from hub.agent_runtime_v2.supervisor_reviewer import create_reviewer, observe_reviewer, BOOTSTRAP
from hub.agent_runtime_v2.supervisor_reviewer_delivery import send_review, observe_review
from hub.agent_runtime_v2.supervisor_sessions import session_status
from hub.store import Conflict
from test_supervisor_service import setup, reviewed

FP="e"*64
REVIEWER_URL="https://chatgpt.com/c/independent-reviewer-fixture"

def fixture_controller(service,log,worker):
    controller=SimpleNamespace(supervisor=service,transcript=log,
        engine=SimpleNamespace(lock=asyncio.Lock(),jobs={}),state={"enabled":False})
    bridge=SimpleNamespace(bound_url=None,pending=None)
    page={"url":"https://chatgpt.com/","composer":True,"user_messages":[],"replies":[]}
    calls=[]
    async def select(chat):
        controller.state["chat_id"]=chat
    async def read():
        return page
    async def send(text,**options):
        calls.append(text)
        if len(calls)==1:
            assert text==BOOTSTRAP and not options
            log.link(controller.state["chat_id"],REVIEWER_URL)
            bridge.bound_url=REVIEWER_URL
            page["url"]=REVIEWER_URL
            uid,rid,answer="boot-user","boot-reply","Ready"
        else:
            assert options["expected_turn"]==(REVIEWER_URL,"boot-user","boot-reply")
            assert options["authorize"]()
            pending=service.read(worker)["external_review_pending"]
            uid,rid="review-user","review-reply"
            answer=json.dumps(dict(review_id=pending["review_id"],context_digest=pending["context_digest"],
                review=dict(classification="incomplete",explanation="Second step remains open.",
                            next_step_id="step2",evidence_action_ids=[])))
        page["user_messages"].append(dict(id=uid,text=text))
        page["replies"].append(dict(id=rid,user_id=uid,text=answer))
        bridge.pending={"user_id":uid}
        return dict(sent=True,pending=bridge.pending)
    async def wait_reply(timeout):
        return page["replies"][-1]
    controller.select_context=select
    controller.save=lambda:None
    controller.record_answer=lambda reply:None
    bridge.read=read
    bridge.send=send
    bridge.wait_reply=wait_reply
    controller.bridge=bridge
    return controller,calls

def fake_broker(monkeypatch):
    tickets={}
    def call(request):
        command=request["command"]
        base=dict(ok=True,server_identity_verified=True)
        if command=="remote_review_owner_status":
            return {**base,"supported":True,"enrolled":True}
        if command=="remote_review_prepare":
            ticket=str(len(tickets)+1).zfill(64)
            result=dict(ticket=ticket,binding=request["binding"],state="pending",
                        expires_at=time.time()+300,owner_verified=False,execution_authorized=False)
            tickets[ticket]=result
            return {**base,**result}
        result=tickets[request["ticket"]]
        if command=="remote_review_verify":
            if request["code"]!="123456" or result["state"]!="pending":
                return {**base,"state":"invalid_or_replayed_code","owner_verified":False}
            result.update(state="consumed",owner_verified=True)
        elif command!="remote_review_ticket":
            raise AssertionError(command)
        return {**base,**result}
    monkeypatch.setattr(owner,"_call",call)
    monkeypatch.setattr(owner,"active_connector",lambda fp:fp==FP)
    return tickets

def test_complete_scoped_independent_advisory_cycle(tmp_path,monkeypatch):
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    s=svc.evaluate(worker)
    s=configure_provider(svc,worker,s["revision"],"chatgpt")
    preview=prepare_exchange(svc,worker,s["revision"])
    ctrl,calls=fixture_controller(svc,log,worker)
    with pytest.raises(ValueError):
        asyncio.run(create_reviewer(ctrl,worker,preview["revision"],"create-fixture",False))
    created=asyncio.run(create_reviewer(ctrl,worker,preview["revision"],"create-fixture",True))
    record=created["reviewer_session"]
    assert record["phase"]=="ready" and record["reviewer_url"]==REVIEWER_URL
    assert len(calls)==1 and not ctrl.state["enabled"]
    duplicate=asyncio.run(create_reviewer(ctrl,worker,created["revision"],"other-request",True))
    assert duplicate["reused"] and len(calls)==1
    assert session_status(svc,worker)["reviewer_chat_url"]==REVIEWER_URL
    tickets=fake_broker(monkeypatch)
    request=owner.request(svc,worker,created["revision"],"share_review",FP)
    assert request["state"]=="awaiting_owner_authentication" and not request["owner_verified"]
    denied=owner.complete(svc,request["ticket"],"000000")
    assert not denied["owner_verified"]
    assert not svc.read(worker)["external_review_pending"].get("mcp_handoff")
    granted=owner.complete(svc,request["ticket"],"123456")
    assert granted["owner_verified"] and not granted["execution_authorized"]
    with pytest.raises(Conflict):
        owner.complete(svc,request["ticket"],"123456")
    with pytest.raises(Conflict):
        fetch_mcp_handoff(svc,worker,preview["review_id"],preview["context_digest"])
    fabricated=json.dumps(dict(review_id=preview["review_id"],context_digest=preview["context_digest"],
        review=dict(classification="incomplete",explanation="fabricated",next_step_id="",evidence_action_ids=[])))
    with pytest.raises(Conflict):
        submit_mcp_handoff(svc,worker,preview["review_id"],preview["context_digest"],fabricated)
    with pytest.raises(Conflict):
        import_exchange(svc,worker,granted["revision"],fabricated,True)
    with pytest.raises(Conflict):
        asyncio.run(send_review(ctrl,worker,granted["revision"],"f"*64))
    sent=asyncio.run(send_review(ctrl,worker,granted["revision"],FP))
    assert sent["reviewer_packet_sent"] and len(calls)==2
    duplicate=asyncio.run(send_review(ctrl,worker,sent["revision"],FP))
    assert duplicate["reused"] and len(calls)==2
    observed=asyncio.run(observe_review(ctrl,worker))
    assert observed["state"]=="awaiting_human_confirmation"
    assert observed["reviewer_conversation_observed"] and not observed["reviewer_identity_verified"]
    assert not svc.read(worker).get("semantic_review")
    confirmation=owner.request(svc,worker,observed["revision"],"confirm_review",FP)
    assert confirmation["ticket"]!=request["ticket"]
    confirmed=owner.complete(svc,confirmation["ticket"],"123456")
    assert confirmed["owner_verified"] and not confirmed["execution_authorized"]
    s=svc.read(worker)
    assert s["semantic_review"]["owner_confirmation_ticket"]==confirmation["ticket"]
    assert s["semantic_review"]["reviewer_conversation_observed"]
    assert s["enabled"] and s["verified_steps"]==["step1"] and not s["automatic_feedback"]
    assert s["last_feedback_receipt"] is None and len(calls)==2

def test_unavailable_owner_fails_closed(monkeypatch):
    monkeypatch.setattr(owner,"_call",lambda **kw:{"ok":False})
    assert owner.status()["state"]=="owner_upgrade_required"

def test_empty_reviewer_reservation_recovers_without_duplicate_send(tmp_path):
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(worker)
    state=configure_provider(svc,worker,state["revision"],"chatgpt")
    ctrl,calls=fixture_controller(svc,log,worker)
    original_read=ctrl.bridge.read
    ready=False
    async def read():
        page=await original_read()
        return {**page,"composer":ready}
    ctrl.bridge.read=read
    first=asyncio.run(create_reviewer(ctrl,worker,state["revision"],"recovery-fixture",True))
    assert first["reviewer_session"]["phase"]=="connection_attention" and not calls
    with pytest.raises(Conflict):
        asyncio.run(observe_reviewer(ctrl,worker))
    opened=[]
    ctrl.bridge.tab_id=None
    async def reopen(url):
        assert url is None
        opened.append(url)
        ctrl.bridge.tab_id="fresh-tab"
    ctrl.bridge.open_conversation=reopen
    ready=True
    result=asyncio.run(observe_reviewer(ctrl,worker))
    assert result["reviewer_session"]["phase"]=="ready" and len(calls)==1 and len(opened)==1
    again=asyncio.run(observe_reviewer(ctrl,worker))
    assert again["reused"] and len(calls)==1

def test_observed_bootstrap_after_url_transition_is_not_resent(tmp_path):
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(worker)
    state=configure_provider(svc,worker,state["revision"],"chatgpt")
    ctrl,calls=fixture_controller(svc,log,worker)
    # Reserve without sending, then model the observed prior submission whose
    # receipt was lost before the final conversation URL was saved.
    original_read=ctrl.bridge.read
    async def not_ready():
        return {**(await original_read()),"composer":False}
    ctrl.bridge.read=not_ready
    first=asyncio.run(create_reviewer(ctrl,worker,state["revision"],"url-transition",True))
    reviewer=first["reviewer_session"]["reviewer_chat_id"]
    assert not calls
    ctrl.state.update(chat_id=reviewer,pending_outbound_text=BOOTSTRAP,
                      outbound_stage="submission_started")
    async def active():
        return {"id":"existing-tab","url":REVIEWER_URL}
    ctrl.bridge.browser=SimpleNamespace(native_active_tab=active)
    ctrl.bridge.save_binding=lambda url:None
    ctrl.bridge.read=lambda:asyncio.sleep(0,result={"url":REVIEWER_URL,
        "user_messages":[{"id":"observed-user","text":BOOTSTRAP}],
        "replies":[{"id":"observed-reply","user_id":"observed-user","text":"Ready"}],
        "generating":False,"overlay":False,"login_required":False,"composer":True,"draft":""})
    def delivery(result):
        assert result["sent"] and result["pending"]["user_id"]=="observed-user"
        ctrl.state["pending_outbound_text"]=None
    ctrl.record_delivery=delivery
    result=asyncio.run(observe_reviewer(ctrl,worker))
    assert result["reviewer_session"]["phase"]=="ready"
    assert result["reviewer_session"]["reviewer_url"]==REVIEWER_URL
    assert not calls

def test_stale_owner_request_not_consumed(tmp_path,monkeypatch):
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    s=svc.evaluate(worker)
    s=configure_provider(svc,worker,s["revision"],"chatgpt")
    preview=prepare_exchange(svc,worker,s["revision"])
    ctrl,_=fixture_controller(svc,log,worker)
    created=asyncio.run(create_reviewer(ctrl,worker,preview["revision"],"stale-fixture",True))
    tickets=fake_broker(monkeypatch)
    request=owner.request(svc,worker,created["revision"],"share_review",FP)
    svc._save(svc.read(worker),guidance="Changed revision")
    with pytest.raises(Conflict):
        owner.complete(svc,request["ticket"],"123456")
    assert tickets[request["ticket"]]["state"]=="pending"



def test_approved_review_scheduler_exact_idle_and_once(tmp_path,monkeypatch):
    from hub.agent_runtime_v2.supervisor_reviewer_delivery import maybe_send_approved_review
    from test_supervisor_service import remote
    store,_,worker,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,'A');s=svc.evaluate(worker)
    s=configure_provider(svc,worker,s['revision'],'chatgpt')
    s=svc.observe_worker(worker,remote(plan,text='A verified; B open.'),s['revision'])
    ctrl,calls=fixture_controller(svc,log,worker)
    created=asyncio.run(create_reviewer(ctrl,worker,s['revision'],'scheduled-fixture',True))
    preview=prepare_exchange(svc,worker,created['revision']);record=created['reviewer_session']
    reviewer=record['reviewer_chat_id'];worker_url=log.remote(worker)
    worker_report=svc.worker_observation(svc.read(worker))
    def sample(u,r):return dict(generating=False,composer=True,user_id=u,reply_id=r,reply_user_id=u)
    samples={worker_url:sample(worker_report['request_id'],worker_report['reply_id']),REVIEWER_URL:sample('boot-user','boot-reply')}
    original_read=ctrl.bridge.read
    async def read():return {**(await original_read()),'generating':False}
    ctrl.bridge.read=read
    async def observe(urls):
        assert urls=={worker_url,REVIEWER_URL}
        return samples
    ctrl.bridge.observe_linked_activity=observe
    original_select=ctrl.select_context
    async def select(chat,*,existing_only=False):
        assert existing_only and chat==reviewer
        await original_select(chat)
        ctrl.bridge.bound_url=REVIEWER_URL
    ctrl.select_context=select
    async def exercise():
        assert await maybe_send_approved_review(ctrl,worker,samples) is None
        fake_broker(monkeypatch)
        req=owner.request(svc,worker,svc.read(worker)['revision'],'share_review',FP)
        owner.complete(svc,req['ticket'],'123456')
        assert svc.reporting_stage(svc.read(worker))=='review_delivery_ready'
        samples[worker_url]['generating']=True
        assert await maybe_send_approved_review(ctrl,worker,samples) is None
        samples[worker_url]['generating']=False
        samples[REVIEWER_URL]['draft_present']=True
        assert await maybe_send_approved_review(ctrl,worker,samples) is None
        samples[REVIEWER_URL]['draft_present']=False
        ctrl.state['chat_id']='unrelated'
        assert await maybe_send_approved_review(ctrl,worker,samples) is None
        ctrl.state['chat_id']=worker;ctrl.bridge.bound_url=worker_url
        sent=await maybe_send_approved_review(ctrl,worker,samples)
        assert sent['reviewer_packet_sent'] and not sent['execution_authorized']
        assert len(calls)==2 and ctrl.state['chat_id']==reviewer
        assert await maybe_send_approved_review(ctrl,worker,samples) is None
        assert len(calls)==2
    asyncio.run(exercise())

def test_stage7_auto_reviewer_before_worker_link(tmp_path):
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A");state=svc.evaluate(worker)
    with store.connect() as db:
        db.execute("DELETE FROM bridge_chat_links WHERE chat_id=?",(worker,))
    state=svc.enable_autonomous_handoff(worker,state["revision"])
    assert state["handoff_mode"]=="autonomous" and not state["automatic_feedback"]
    assert state["feedback_url"] is None
    ctrl,calls=fixture_controller(svc,log,worker)
    result=asyncio.run(create_reviewer(ctrl,worker,state["revision"],"stage7-auto",True))
    assert result["reviewer_session"]["phase"]=="ready" and len(calls)==1
    session=session_status(svc,worker)
    assert session["worker_link_required"] and session["reviewer_session_observed"]
    with pytest.raises(Conflict):owner.reviewer_binding(svc,worker,svc.read(worker))
    from test_supervisor_service import URL
    log.configure(worker,"mcp",url=URL)
    assert not svc.read(worker)["automatic_feedback"]
    record,worker_url=owner.reviewer_binding(svc,worker,svc.read(worker))
    assert worker_url==URL and record["reviewer_url"]==REVIEWER_URL


def test_stage7_manual_and_saved_reviewer(tmp_path):
    from hub.agent_runtime_v2.supervisor_reviewer import reviewer_candidates
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.store import Store
    store,_,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    reviewed(store,anchor,"A");state=svc.evaluate(worker)
    state=configure_provider(svc,worker,state["revision"],"chatgpt")
    ctrl,calls=fixture_controller(svc,log,worker)
    async def select(chat,**kwargs):
        ctrl.state["chat_id"]=chat;ctrl.bridge.bound_url=log.remote(chat)
    ctrl.select_context=select
    async def read():
        return {"url":ctrl.bridge.bound_url,"composer":True,"generating":False,"draft":"",
          "user_messages":[{"id":"prior-user","text":"Please review"}],
          "replies":[{"id":"prior-reply","user_id":"prior-user","text":"Ready"}]}
    ctrl.bridge.read=read
    with pytest.raises(Conflict):
        asyncio.run(create_reviewer(ctrl,worker,state["revision"],"stage7-self",True,"manual",log.remote(worker)))
    result=asyncio.run(create_reviewer(ctrl,worker,state["revision"],"stage7-manual",True,"manual",REVIEWER_URL))
    record=result["reviewer_session"];reviewer=record["reviewer_chat_id"]
    assert record["phase"]=="ready" and record["attachment_observed"] and not record.get("bootstrap_receipt")
    assert not calls and not result["execution_authorized"]
    assert session_status(svc,worker)["reviewer_session_observed"]
    assert Supervisor(Store(store.path)).read(worker)["reviewer_session"]["reviewer_chat_id"]==reviewer
    assert reviewer in [c["chat_id"] for c in reviewer_candidates(svc,worker)]
    result=asyncio.run(create_reviewer(ctrl,worker,svc.read(worker)["revision"],"stage7-saved",True,"saved",reviewer))
    assert result["reviewer_session"]["reviewer_chat_id"]==reviewer and not calls
    result=asyncio.run(create_reviewer(ctrl,worker,svc.read(worker)["revision"],"stage7-by-id",True,"manual",reviewer))
    assert result["reviewer_session"]["reviewer_chat_id"]==reviewer and not calls
    assert owner.reviewer_binding(svc,worker,svc.read(worker))[0]["reviewer_chat_id"]==reviewer


def test_stage10_mcp_only_recipient_without_url(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import approve_mcp_handoff,confirm_mcp_submission
    store,chats,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    # Existing worker fixture has a URL, but recipient deliberately does not.
    # Register local identities through the same external binding contract.
    with store.connect() as db:
        db.execute("INSERT INTO external_chat_bindings VALUES(?,?)",("fixture-worker-mcp",worker))
    reviewer=chats.create(chats.get(worker)["project_id"],conversation_key="fixture-reviewer-mcp")["id"]
    log.configure(reviewer,"mcp")
    assert log.remote(reviewer) is None
    reviewed(store,anchor,"A")
    state=svc.evaluate(worker)
    state=configure_provider(svc,worker,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,worker,state["revision"])
    grant=approve_mcp_handoff(svc,worker,preview["revision"],preview["review_id"],
                             preview["context_digest"],True,reviewer_chat_id=reviewer)
    args=(svc,worker,preview["review_id"],preview["context_digest"])
    token=grant["invitation_token"]
    assert token not in json.dumps(svc.read(worker))
    with pytest.raises(Conflict):fetch_mcp_handoff(*args)
    with pytest.raises(Conflict):fetch_mcp_handoff(*args,reviewer_chat_id=worker,invitation_token=token)
    with pytest.raises(Conflict):fetch_mcp_handoff(*args,reviewer_chat_id=reviewer,invitation_token="x"*43)
    credentials=dict(reviewer_chat_id=reviewer,invitation_token=token)
    packet=fetch_mcp_handoff(*args,**credentials)
    assert packet["identity_exchange"]["reviewer_chat_id"]==reviewer
    assert not packet["remote_sent"]
    reply=json.dumps(dict(review_id=preview["review_id"],context_digest=preview["context_digest"],
        review=dict(classification="incomplete",explanation="Second step remains open.",
                    next_step_id="step2",evidence_action_ids=[])))
    with pytest.raises(Conflict):submit_mcp_handoff(*args,reply)
    returned=submit_mcp_handoff(*args,reply,**credentials)
    assert returned["recipient_invitation_validated"] and not returned["reviewer_identity_verified"]
    assert not svc.read(worker).get("semantic_review")
    assert submit_mcp_handoff(*args,reply,**credentials)["submission_id"]==returned["submission_id"]
    with pytest.raises(Conflict):fetch_mcp_handoff(*args,**credentials)
    confirmed=confirm_mcp_submission(svc,worker,returned["revision"],returned["submission_id"],True)
    assert confirmed["review"]["local_mcp_pair"]["reviewer_chat_id"]==reviewer
    assert session_status(svc,worker)["mcp_identity_exchange"]["transport"]=="mcp"
    assert not confirmed["remote_sent"] and not svc.read(worker)["automatic_feedback"]


def test_stage11_intent_is_idempotent_and_fails_closed(tmp_path):
    from hub.agent_runtime_v2.supervisor_sessions import session_status
    store,chats,worker,log,svc,anchor,_,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(worker)
    args=dict(request_message_id=request,anchor_task_id=anchor["id"],
              auto_reviewer=True,reviewer_instruction="Inspect model settings persistence",user_confirmed=True)
    saved=svc.provision(worker,**args)
    assert svc.provision(worker,**args)["revision"]==saved["revision"]
    assert saved["reviewer_intent"]["instruction"]==args["reviewer_instruction"]
    with pytest.raises(Conflict):
        svc.provision(worker,**{**args,"reviewer_instruction":"Different question"})
    view=session_status(svc,worker)["mcp_workflow"]
    assert view["state"]=="capability_missing"
    assert "authenticated_worker_context" in view["missing"]
    assert not view["sharing_authorized"] and not view["continuation_authorized"]
    assert not svc.read(worker).get("reviewer_session")
    preview=prepare_exchange(svc,worker,saved["revision"])
    assert args["reviewer_instruction"] in preview["prompt"]


def test_stage11_receipt_is_not_remote_identity_or_owner_confirmation(tmp_path):
    from hub.agent_runtime_v2.supervisor_chatgpt import approve_mcp_handoff,acknowledge_mcp_invitation,confirm_mcp_submission
    store,chats,worker,log,svc,anchor,_,_,_=setup(tmp_path)
    with store.connect() as db:
        db.execute("INSERT INTO external_chat_bindings VALUES(?,?)",("receipt-worker",worker))
    reviewer=chats.create(chats.get(worker)["project_id"],conversation_key="receipt-reviewer")["id"]
    log.configure(reviewer,"mcp")
    reviewed(store,anchor,"A")
    state=svc.evaluate(worker)
    state=configure_provider(svc,worker,state["revision"],"chatgpt")
    preview=prepare_exchange(svc,worker,state["revision"])
    grant=approve_mcp_handoff(svc,worker,preview["revision"],preview["review_id"],
        preview["context_digest"],True,reviewer_chat_id=reviewer)
    args=(svc,worker,preview["review_id"],preview["context_digest"])
    credentials=dict(reviewer_chat_id=reviewer,invitation_token=grant["invitation_token"])
    packet=fetch_mcp_handoff(*args,**credentials)
    delivery=packet["delivery"]
    assert delivery["state"]=="pending_recipient_turn" and delivery["acknowledged_at"] is None
    with pytest.raises(Conflict):acknowledge_mcp_invitation(*args,**{**credentials,"reviewer_chat_id":worker},delivery_id=delivery["delivery_id"])
    ack=acknowledge_mcp_invitation(*args,**credentials,delivery_id=delivery["delivery_id"])
    assert ack["delivery"]["acknowledged_at"] and not ack["remote_identity_verified"]
    assert acknowledge_mcp_invitation(*args,**credentials,delivery_id=delivery["delivery_id"])==ack
    reply=json.dumps(dict(review_id=preview["review_id"],context_digest=preview["context_digest"],
        review=dict(classification="incomplete",explanation="Second step remains open.",next_step_id="step2",evidence_action_ids=[])))
    returned=submit_mcp_handoff(*args,reply,**credentials)
    assert returned["return_delivery"]["state"]=="awaiting_owner_confirmation"
    assert not svc.read(worker).get("semantic_review")
    saved=confirm_mcp_submission(svc,worker,returned["revision"],returned["submission_id"],True)
    assert saved["review"]["return_delivery"]["state"]=="owner_confirmed_not_worker_acknowledged"
    assert saved["review"]["return_delivery"]["acknowledged_at"] is None
    assert not saved["remote_sent"]
    pulled=svc.pull_advisory(worker)
    assert pulled["advisory"]["return_delivery"]["delivery_id"]==saved["review"]["return_delivery"]["delivery_id"]
    with pytest.raises(Conflict):svc.acknowledge_advisory(worker,pulled["revision"],"wrong")
    receipt=svc.acknowledge_advisory(worker,pulled["revision"],pulled["advisory_id"])
    assert receipt["receipt"]["remote_identity_verified"] is False
    assert receipt["receipt"]["return_delivery_id"]==saved["review"]["return_delivery"]["delivery_id"]
    current=svc.read(worker)
    assert current["semantic_review"]==current["external_review_history"][-1]
    assert session_status(svc,worker)["mcp_workflow"]["return_delivery"]["state"]=="caller_acknowledged_not_worker_verified"
    again=svc.pull_advisory(worker)
    assert again["acknowledged"] and again["advisory_id"]==pulled["advisory_id"]
    assert not again["continuation_authorized"]
