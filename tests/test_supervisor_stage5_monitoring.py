"""Stage 5: actual watcher scheduling and local evidence boundaries."""
import asyncio
from types import SimpleNamespace

import pytest

from hub.bridge_controller import BridgeController
from hub.owner_policy import Snapshot
from test_supervisor_service import setup, reviewed


@pytest.fixture(autouse=True)
def isolated_owner_policy(monkeypatch):
    """Stage 14 fixtures exercise the no-persistent-policy fallback."""
    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": Snapshot())
    monkeypatch.setattr("hub.owner_broker.authorize_action",
                        lambda request: {"allowed":False,"reason":"fixture_safe"})


def test_exact_command_blocker_names_authorized_correction(tmp_path):
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    store.event(anchor['id'],'director_exact_command',{'route':'mcp_direct','arguments':{'command':'py -3 index.py'}})
    store.update(anchor['id'],state='waiting_review')
    state=svc.evaluate(chat)
    assert state['state']=='waiting_user'
    assert 'direct_command_correct' in state['review_context']['advisory']['message']
    assert 'direct_command_correct' in state['guidance'] or not state['guidance']


@pytest.mark.parametrize("busy_kind", ["active_job", "stalled_play"])
def test_local_supervision_is_independent_of_play_and_jobs(tmp_path, busy_kind):
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path,True)

    async def exercise():
        evidence_observed=asyncio.Event()
        play_entered=asyncio.Event()
        never=asyncio.Event()
        sends=[]
        original=svc.evaluate

        def observe(chat_id,*args,**kwargs):
            state=original(chat_id,*args,**kwargs)
            if state.get("verified_steps")==["step1"]:
                evidence_observed.set()
            return state

        async def tick():
            play_entered.set()
            await never.wait()

        async def send(*args,**kwargs):
            sends.append((args,kwargs))
            raise AssertionError("Periodic monitor must never send")

        controller=BridgeController.__new__(BridgeController)
        controller.supervisor=svc
        controller.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
        controller.state={"enabled":False,"phase":"idle"}
        controller.bridge=SimpleNamespace(send=send)
        controller._supervisor_poll_at=-100
        controller.tick=tick
        svc.evaluate=observe
        job=None
        if busy_kind=="active_job":
            job=asyncio.create_task(never.wait())
            controller.engine.jobs["unrelated"]=job
            reviewed(store,anchor,"A")
        watcher=asyncio.create_task(controller.watch())
        try:
            if busy_kind=="stalled_play":
                await asyncio.wait_for(play_entered.wait(),4)
                reviewed(store,anchor,"A")
            await asyncio.wait_for(evidence_observed.wait(),10)
            assert svc.read(chat)["verified_steps"]==["step1"]
            assert svc.read(chat)["enabled"]
            assert not svc.read(chat).get("pending_feedback")
            assert not sends
            assert controller.state=={"enabled":False,"phase":"idle"}
            if job is not None:
                assert not job.done() and not play_entered.is_set()
        finally:
            watcher.cancel()
            await asyncio.gather(watcher,return_exceptions=True)
            if job is not None:
                job.cancel()
                await asyncio.gather(job,return_exceptions=True)
        assert not any(t.get_name()=="supervisor-local-monitor"
                       for t in asyncio.all_tasks() if not t.done())

    asyncio.run(exercise())


def test_complete_criteria_do_not_hide_running_or_pending_effects(tmp_path):
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    second=chats.submit(chat,"Second effect","inspect","stage5-second")
    reviewed(store,second,"B")
    third=chats.submit(chat,"Outstanding effect","inspect","stage5-third")
    busy=svc.evaluate(chat)
    assert busy["enabled"] and busy["state"]=="working"
    assert busy["review_context"]["advisory"]["classification"]=="working"
    advisory=svc.pull_advisory(chat)["advisory"]
    assert advisory is not None and not advisory["goal_verified"]
    assert advisory["classification"]=="working"
    pending=store.begin_action(third["id"],"read_file",{"path":"pending-fixture"})
    store.update(third["id"],state="done",result="Fixture task ended with unresolved effect")
    waiting=svc.evaluate(chat)
    assert waiting["enabled"] and waiting["reason"]=="unreconciled_action"
    assert waiting["review_context"]["advisory"]["classification"]=="blocked"
    advisory=svc.pull_advisory(chat)["advisory"]
    assert advisory is not None and not advisory["goal_verified"]
    assert not svc.pull_advisory(chat)["continuation_authorized"]
    store.end_action(pending,{"content":"resolved"})
    done=svc.evaluate(chat)
    assert done["state"]=="done" and not done["enabled"]
    assert svc.pull_advisory(chat)["advisory"] is None

def test_bound_worker_report_uses_existing_monitor_and_completion_gate(tmp_path):
    from test_supervisor_service import URL, remote
    from hub.agent_runtime_v2.supervisor_advisor import basis
    from hub.agent_runtime_v2.supervisor_providers import prepare_review_context

    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    page=remote(plan,text="Worker report: first effect completed.",generating=True)
    reads=[]
    sends=[]
    class Bridge:
        tab_id="existing-exact-tab"
        bound_url=URL
        async def read(self):
            reads.append(True)
            return dict(page)
        async def send(self,*args,**kwargs):
            sends.append(True)
            raise AssertionError("Observation never dispatches")
    controller=BridgeController.__new__(BridgeController)
    controller.supervisor=svc
    controller.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
    controller.state={"chat_id":chat,"enabled":False}
    controller.transcript=log
    controller.bridge=Bridge()
    async def tick():
        controller._supervisor_poll_at=-100
        await controller.supervisor_tick()

    async def exercise():
        await tick()
        state=svc.read(chat)
        assert state["worker_observation"]["phase"]=="generating"
        assert svc.pull_advisory(chat)["advisory"]["classification"]=="working"
        assert not state["recommend_send"]
        _,_,_,old_basis=basis(svc,chat)
        await tick()
        assert svc.read(chat)["revision"]==state["revision"]
        page["generating"]=False
        await tick()
        state=svc.read(chat)
        assert state["worker_observation"]["phase"]=="report_observed"
        context=svc.feedback_review_packet(chat)["review_context"]
        assert context["reply_review"]["excerpt"]=="Worker report: first effect completed."
        assert not context["reply_review"]["automatic_send_eligible"]
        _,_,_,digest=basis(svc,chat)
        assert digest!=old_basis
        preview=prepare_review_context(context,digest,include_reply_excerpt=True)
        assert preview["worker_observation"]["phase"]=="report_observed"
        assert preview["reply_review"]["excerpt"]==context["reply_review"]["excerpt"]
        advisory=svc.pull_advisory(chat)
        assert not advisory["continuation_authorized"]
        assert not advisory["remote_sent"]
        assert "reply_review" not in advisory["advisory"]["worker_observation"]
        # A different tab must not contribute current report evidence.
        page["url"]="https://chatgpt.com/c/other-fixture"
        await tick()
        assert svc.read(chat)["worker_observation"]["phase"]=="unknown"
        page["url"]=URL
        page["generating"]=True
        await tick()
        second=chats.submit(chat,"Second effect","inspect","worker-report-second")
        reviewed(store,second,"B")
        await tick()
        assert svc.read(chat)["enabled"]
        assert not svc.pull_advisory(chat)["advisory"]["goal_verified"]
        page["generating"]=False
        page["rate_limited"]=True
        await tick()
        assert svc.read(chat)["worker_observation"]["phase"]=="blocked"
        assert svc.read(chat)["enabled"]
        page["rate_limited"]=False
        page["replies"]=[{"id":"final-report","user_id":"human-1","text":"Both effects completed."}]
        await tick()
        assert svc.read(chat)["state"]=="done"
        assert not svc.read(chat)["enabled"]
        assert not sends
        assert len(reads)==8
    asyncio.run(exercise())

def test_observed_report_remains_bound_to_original_evidence(tmp_path):
    from test_supervisor_service import URL, remote
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    report=remote(plan,text="First effect completed.")
    state=svc.observe_worker(chat,report,state["revision"])
    assert svc.worker_summary(state)["report_current"]
    # Looking at another chat must not overwrite the observed worker report.
    controller=BridgeController.__new__(BridgeController)
    controller.supervisor=svc
    controller.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
    controller.state={"chat_id":"reviewer-tab","enabled":False}
    controller.transcript=log
    controller.bridge=SimpleNamespace(tab_id="reviewer",bound_url="https://chatgpt.com/c/reviewer")
    controller._supervisor_poll_at=-100
    asyncio.run(controller.supervisor_tick())
    assert svc.worker_summary(svc.read(chat))["report_current"]
    second=chats.submit(chat,"Second effect","inspect","worker-report-stale")
    reviewed(store,second,"B")
    state=svc.evaluate(chat)
    assert state["enabled"] and not svc.worker_summary(state)["report_current"]
    assert not svc.pull_advisory(chat)["advisory"]["goal_verified"]
    state=svc.observe_worker(chat,report,state["revision"])
    assert not svc.worker_summary(state)["report_current"]
    assert svc.evaluate(chat)["enabled"]
    # A new actually observed response can accompany verified local evidence.
    state=svc.read(chat)
    svc.observe_worker(chat,remote(plan,reply_id="new-report",text="Both effects completed."),
                       state["revision"])
    assert svc.evaluate(chat)["state"]=="done"
    final=svc.pull_advisory(chat)
    assert final["completion_report"]["reply_id"]=="new-report"
    assert not final["continuation_authorized"]

def test_monitor_only_collects_existing_bound_reviewer_receipt(tmp_path,monkeypatch):
    from hub.agent_runtime_v2 import supervisor_reviewer_delivery as delivery
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    reviewer_url="https://chatgpt.com/c/reviewer-fixture"
    record={"objective_id":state["task_id"],"plan_version":state["plan_version"],
            "reviewer_chat_id":"reviewer-fixture","reviewer_url":reviewer_url,
            "review_delivery":{"state":"awaiting_reply","user_id":"owner-approved-fixture-receipt"}}
    svc._save(state,reviewer_session=record)
    calls=[]
    async def collect(controller,worker,*,bound_only=False):
        assert bound_only is True
        calls.append(worker)
    monkeypatch.setattr(delivery,"observe_review",collect)
    controller=BridgeController.__new__(BridgeController)
    controller.supervisor=svc
    controller.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
    controller.state={"chat_id":"reviewer-fixture","enabled":False}
    controller.transcript=log
    controller.bridge=SimpleNamespace(tab_id="existing-reviewer-tab",bound_url=reviewer_url)
    async def tick():
        controller._supervisor_poll_at=-100
        await controller.supervisor_tick()
    async def exercise():
        await tick()
        assert calls==[chat]
        controller.bridge.bound_url="https://chatgpt.com/c/unrelated"
        await tick()
        assert calls==[chat]
        controller.bridge.bound_url=reviewer_url
        state=svc.read(chat)
        svc._save(state,reviewer_session={**record,"review_delivery":{"state":"send_uncertain","user_id":"fixture"}})
        await tick()
        assert calls==[chat]
    asyncio.run(exercise())

def test_local_preview_scheduler_preserves_existing_exchange(tmp_path,monkeypatch):
    from test_supervisor_service import remote
    from hub.agent_runtime_v2 import supervisor_chatgpt as ext
    from hub.agent_runtime_v2 import supervisor_remote_owner as owner
    from hub.store import Conflict
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=ext.configure_provider(svc,chat,state["revision"],"chatgpt")
    state=svc.observe_worker(chat,remote(plan,text="First effect complete."),
                             state["revision"])
    state=svc._save(state,reviewer_session={"phase":"ready",
        "objective_id":state["task_id"],"plan_version":state["plan_version"]})
    monkeypatch.setattr(owner,"reviewer_binding",lambda *a: ({},None))
    assert svc.reporting_stage(state)=="review_prepare"
    preview=ext.maybe_prepare_exchange(svc,chat)
    assert preview["remote_sent"] is False and preview["advisory_only"]
    state=svc.read(chat)
    assert svc.reporting_stage(state)=="review_preview"
    assert ext.maybe_prepare_exchange(svc,chat) is None
    assert svc.read(chat)["revision"]==state["revision"]
    assert not state["external_review_pending"].get("mcp_handoff")
    log.append(chat,"user","user_to_chatgpt","A new human turn",key="new-turn")
    assert not svc.worker_summary(svc.read(chat))["report_current"]
    with pytest.raises(Conflict,match="Current worker report"):
        ext.prepare_exchange(svc,chat,state["revision"])
    assert svc.read(chat)["external_review_pending"]["review_id"]==preview["review_id"]
    state=svc.read(chat)
    state=svc.observe_worker(chat,remote(plan,reply_id="fresh-report",text="Updated evidence report."),
                             state["revision"])
    assert svc.reporting_stage(state)=="review_prepare"
    fresh=ext.maybe_prepare_exchange(svc,chat)
    assert fresh["review_id"]!=preview["review_id"]
    state=svc.read(chat)
    assert svc.list_supervisors()[0]["reporting_stage"]=="review_preview"
    # Simulate an already confirmed advisory record in isolated test storage.
    digest=state["external_review_pending"]["basis"]
    state=svc._save(state,external_review_pending=None,semantic_review={
        "basis":digest,"provider":"chatgpt","classification":"incomplete",
        "advisory_only":True})
    assert svc.reporting_stage(state)=="review_recorded"
    assert ext.maybe_prepare_exchange(svc,chat) is None
    assert svc.read(chat)["revision"]==state["revision"]


def test_autonomous_completion_waits_for_report_and_confirmed_review(tmp_path):
    from test_supervisor_service import remote
    from hub.agent_runtime_v2 import supervisor_chatgpt as ext
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=svc._save(state,handoff_mode="autonomous",review_provider="chatgpt")
    second=chats.submit(chat,"Second effect","inspect","final-review-second")
    reviewed(store,second,"B")
    state=svc.evaluate(chat)
    assert state["enabled"] and state["reason"]=="worker_report_unconfirmed"
    state=svc.observe_worker(chat,remote(plan,reply_id="final-report",text="Both effects completed."),state["revision"])
    state=svc.evaluate(chat)
    assert state["enabled"] and state["reason"]=="final_review_pending"
    assert not svc.feedback_review_packet(chat)["goal_verified"]
    preview=ext.prepare_exchange(svc,chat,state["revision"])
    assert not preview["remote_sent"]
    assert svc.evaluate(chat)["enabled"]


def test_final_review_requires_exact_independent_confirmed_receipt(tmp_path):
    from test_supervisor_service import remote
    from hub.agent_runtime_v2 import supervisor_chatgpt as ext
    from hub.agent_runtime_v2.supervisor_advisor import basis
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=svc._save(state,handoff_mode="autonomous",review_provider="chatgpt")
    second=chats.submit(chat,"Second effect","inspect","final-confirmed-second")
    reviewed(store,second,"B")
    state=svc.evaluate(chat)
    state=svc.observe_worker(chat,remote(plan,reply_id="final-report",text="Both effects completed."),state["revision"])
    state=svc.evaluate(chat)
    # Synthetic records in isolated test storage only; no browser or owner calls.
    record={"objective_id":state["task_id"],"plan_version":state["plan_version"],
        "reviewer_chat_id":"fixture-reviewer","reviewer_url":"https://chatgpt.com/c/fixture-reviewer",
        "review_delivery":{"state":"reply_recorded","submission_id":"fixture-submission",
            "user_id":"fixture-user","reply_id":"fixture-reply"}}
    state=svc._save(state,reviewer_session=record)
    _,packet,digest=ext._snapshot(svc,chat,state["revision"])
    review={"classification":"no_findings","source":"approved_mcp_handoff","advisory_only":True,
        "reviewer_conversation_observed":True,"owner_confirmation_ticket":"fixture-confirmation",
        "share_owner_approval_ticket":"fixture-share","submission_id":"fixture-submission",
        "reviewer_reply_id":"fixture-reply","reviewer_user_id":"fixture-user",
        "reviewer_chat_id":"fixture-reviewer","reviewer_url":record["reviewer_url"],
        "basis":digest,"context_digest":packet["context_digest"],"evidence_action_ids":[],
        "explanation":"No unresolved issue in fixture evidence.","next_step_id":""}
    wrong={**review,"reviewer_reply_id":"unrelated"}
    state=svc._save(state,semantic_review=wrong,external_review_history=[wrong])
    assert not svc.final_review_current(state)
    assert svc.evaluate(chat)["enabled"]
    state=svc.read(chat)
    state=svc._save(state,semantic_review=review,external_review_history=[review])
    assert svc.final_review_current(state)
    assert svc.evaluate(chat)["state"]=="done"


def test_independent_activity_projection_without_selected_tab(tmp_path):
    from test_supervisor_service import URL
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    controller=BridgeController.__new__(BridgeController)
    controller.supervisor=svc
    controller.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
    controller.state={'chat_id':'unrelated','enabled':False}
    controller.transcript=log
    sample={'generating':True,'composer':True}
    async def observe(urls):
        assert urls=={URL}
        return {URL:dict(sample)}
    controller.bridge=SimpleNamespace(observe_linked_activity=observe)
    async def exercise():
        controller._supervisor_poll_at=-100
        await controller.supervisor_tick()
        assert svc.activity_summary(svc.read(chat))['worker']['remote_state']=='generating'
        sample.update(generating=False,user_id='u',reply_id='r',reply_user_id='u')
        controller._supervisor_poll_at=-100
        await controller.supervisor_tick()
        assert svc.activity_summary(svc.read(chat))['worker']['remote_state']=='idle'
        sample.update(rate_limited=True)
        controller._supervisor_poll_at=-100
        await controller.supervisor_tick()
        assert svc.activity_summary(svc.read(chat))['worker']['remote_state']=='blocked'
        assert controller.state=={'chat_id':'unrelated','enabled':False}
    asyncio.run(exercise())


def test_background_worker_report_and_missing_status_hint(tmp_path):
    from test_supervisor_service import URL, remote, reviewed
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path,True)
    reviewed(store,anchor,'A')
    state=svc.evaluate(chat)
    assert svc.background_report_target(state)==URL
    c=BridgeController.__new__(BridgeController)
    c.supervisor=svc;c.engine=SimpleNamespace(jobs={},lock=asyncio.Lock(),store=store)
    c.state={'chat_id':'unrelated','enabled':False};c.transcript=log
    sample={'generating':False,'composer':True,'user_id':'u','reply_id':'r','reply_user_id':'u'}
    async def observe(urls,*,report_urls=()):
        assert urls=={URL} and report_urls=={URL}
        return {URL:dict(sample)}
    c.bridge=SimpleNamespace(observe_linked_activity=observe)
    async def tick():
        c._supervisor_poll_at=-100
        await c.supervisor_tick()
    async def exercise():
        await tick()
        state=svc.read(chat)
        assert svc.reporting_stage(state)=='observe'
        # A final aligned, anchored ordinary report is advisory evidence only.
        sample['worker_report']={**remote(plan,reply_id='r',text='A verified; B remains open.'),'bound_verified':True}
        await tick()
        state=svc.read(chat)
        assert not svc.worker_report_current(state,svc.worker_observation(state))  # mismatched independent user ID
        sample.update(user_id='human-1',reply_user_id='human-1')
        await tick()
        state=svc.read(chat)
        assert svc.worker_report_current(state,svc.worker_observation(state))
        assert svc.worker_observation(state)['reply_review']['automatic_send_eligible'] is False
        assert c.state=={'chat_id':'unrelated','enabled':False}
        sample.pop('worker_report');sample.update(generating=True)
        await tick()
        assert svc.reporting_stage(svc.read(chat))=='working'
    asyncio.run(exercise())

def test_stage4_new_independent_turn_blocks_old_report_completion(tmp_path):
    from test_supervisor_service import URL,remote
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.store import Store
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,'A')
    second=chats.submit(chat,'Second effect','inspect','stage4-second')
    reviewed(store,second,'B')
    state=svc.read(chat)
    state=svc.observe_worker(chat,remote(plan,reply_id='old-report',text='Both effects recorded'),state['revision'])
    def sample(state,**kw):
        data=dict(generating=False,composer=True,user_id='human-1',reply_id='old-report',reply_user_id='human-1')
        data.update(kw)
        return svc.observe_chat_activity(state,{URL:data})
    state=sample(state,generating=True,user_id='new-turn')
    state=svc.evaluate(chat)
    assert state['enabled'] and state['state']=='working' and not state['recommend_send']
    assert not svc.pull_advisory(chat)['advisory']['goal_verified']
    state=sample(state,approval_required=True)
    state=svc.evaluate(chat)
    assert state['enabled'] and state['state']=='waiting_user'
    state=sample(state,user_id='new-turn',reply_id='new-reply',reply_user_id='new-turn')
    state=svc.evaluate(chat)
    assert state['enabled'] and not svc.worker_summary(state)['report_current']
    assert not svc.pull_advisory(chat)['advisory']['goal_verified']
    state=svc.observe_worker(chat,remote(plan,user_id='new-turn',reply_id='new-reply',text='Final report'),state['revision'])
    state=svc.evaluate(chat)
    assert state['state']=='done' and not state['enabled']
    assert state['completion_record']['worker_reply_id']=='new-reply'
    reopened=Supervisor(Store(store.path))
    assert reopened.pull_advisory(chat)['completion_record']==state['completion_record']
    assert reopened.evaluate(chat)['revision']==state['revision']


def test_stage4_direct_busy_boundary_does_not_close_verified_local_work(tmp_path):
    from test_supervisor_service import remote
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    reviewed(store,anchor,'A')
    second=chats.submit(chat,'Second effect','inspect','stage4-busy-second')
    reviewed(store,second,'B')
    state=svc.evaluate(chat,remote(plan,generating=True))
    assert state['enabled'] and state['state']=='working' and not state.get('completion_record')
    state=svc.evaluate(chat,remote(plan,approval_required=True))
    assert state['enabled'] and state['state']=='waiting_user'
    state=svc.evaluate(chat,remote(plan))
    assert state['state']=='done' and state['completion_record']['verified_steps']==['step1','step2']



def test_stage5_workspace_projection_excludes_private_and_stale_review(tmp_path):
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path)
    s=svc.read(chat)
    d={'state':'awaiting_reply','user_id':'receipt','context_digest':'private-packet','owner_approval_ticket':'private-ticket','reply_text':'private-text'}
    record={'objective_id':s['task_id'],'plan_version':s['plan_version'],'review_delivery':d}
    s=svc._save(s,reviewer_session=record)
    row=next(r for r in svc.list_supervisors() if r['chat_id']==chat)
    assert row['reviewer_delivery']=={'state':'awaiting_reply','user_id':'receipt','reply_id':None,'submission_id':None}
    assert 'completion_record' not in row and 'verified_steps' in row
    s=svc._save(s,reviewer_session={**record,'plan_version':s['plan_version']+1})
    assert next(r for r in svc.list_supervisors() if r['chat_id']==chat)['reviewer_delivery'] is None



def test_final_integration_explicit_remote_worker_needs_first_report(tmp_path):
    from test_supervisor_service import URL,remote
    store,chats,chat,log,svc,anchor,plan,_,_=setup(tmp_path,True)
    reviewed(store,anchor,'A')
    second=chats.submit(chat,'Second effect','inspect','rc24-second')
    reviewed(store,second,'B')
    state=svc.evaluate(chat)
    assert state['enabled'] and state['reason']=='worker_report_unconfirmed'
    assert not svc.pull_advisory(chat)['advisory']['goal_verified']
    state=svc.observe_chat_activity(state,{})
    state=svc.evaluate(chat)
    assert state['enabled'] and not state.get('completion_record')
    state=svc.observe_worker(chat,remote(plan,reply_id='final-report',text='Both reads completed.'),state['revision'])
    state=svc.observe_chat_activity(state,{URL:dict(generating=False,composer=True,user_id='human-1',reply_id='final-report',reply_user_id='human-1')})
    state=svc.evaluate(chat)
    assert state['state']=='done' and state['completion_record']['worker_reply_id']=='final-report'


def test_simple_mission_report_and_lifecycle(tmp_path):
    import json
    from hub.store import Store, Conflict
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2 import supervisor_simple as simple
    from hub.agent_runtime_v2.supervisor_sessions import session_status
    store=Store(tmp_path/"simple.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project)["id"]
    log=BridgeTranscript(store)
    log.append(chat,"user","user_to_chatgpt","Green site, 33 photos, animation, registration",key="mcp-message:original")
    request=log.list(chat)[0]["id"]
    task=chats.submit(chat,"Build website","inspect","simple-anchor")
    svc=Supervisor(store)
    s=svc.provision(chat,request_message_id=request,anchor_task_id=task["id"],supervision_mode="simple",deliverables=["Green site","33 photos","Animation","Registration"],user_confirmed=True)
    assert s["poll_interval_seconds"]==15 and s["idle_seconds"]==120
    assert session_status(svc,chat)["mission_contract"]["mission_id"]==task["id"]
    assert svc.reporting_stage(s)=="working"
    store.update(task["id"],state="done")
    log.append(chat,"chatgpt","chatgpt_to_agent","Working",key="mcp-message:reply1")
    s=simple.ingest_mcp(svc,chat,"reply1","original")
    assert s["simple_reply"]["status"]=="prose" and s["simple_report"] is None
    report=simple.contract(s)["example"]
    report["mission_status"].update(status="mission_done",completed=["deliverable-1","deliverable-2"],remaining=["deliverable-3"],evidence_action_ids=["unknown"])
    log.append(chat,"chatgpt","chatgpt_to_agent",json.dumps(report),key="mcp-message:reply2")
    s=simple.ingest_mcp(svc,chat,"reply2","original")
    data=simple.projection(svc,s)
    assert data["completion_conflict"] and not data["goal_verified"]
    assert [i["reported"] for i in data["deliverables"]]==["completed","completed","remaining","omitted"]
    assert data["unmatched_evidence_ids"]==["unknown"]
    assert simple.ingest_mcp(svc,chat,"reply2","original")["revision"]==s["revision"]
    assert svc.evaluate(chat)["enabled"]
    s=svc.read(chat);advisory=svc.pull_advisory(chat)
    assert advisory["advisory"]["status_only"] and not advisory["continuation_authorized"]
    assert svc.acknowledge_advisory(chat,s["revision"],advisory["advisory_id"])["acknowledged"]
    s=svc.read(chat);s=svc.configure(chat,s["revision"],enabled=False,poll_interval_seconds=20)
    assert not s["enabled"] and s["poll_interval_seconds"]==20
    assert svc.provision(chat,supervision_mode="simple",user_confirmed=True)["state"]=="paused"
    assert Supervisor(Store(store.path)).read(chat)["simple_report"]["report"]["status"]=="mission_done"

def test_simple_stage14_arithmetic_and_identity(tmp_path):
    import json
    from hub.store import Store
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2 import supervisor_simple as simple
    from hub.agent_runtime_v2.supervisor_sessions import session_status
    store=Store(tmp_path/"stage14.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project)["id"]
    log=BridgeTranscript(store)
    goal="Calculate 125 * 8 and 240 * 5"
    log.append(chat,"user","user_to_chatgpt",goal,key="mcp-message:original")
    request=log.list(chat)[0]["id"]
    task=chats.submit(chat,goal,"inspect","stage14-anchor")
    svc=Supervisor(store)
    s=svc.provision(chat,request_message_id=request,anchor_task_id=task["id"],supervision_mode="simple",deliverables=["125 * 8","240 * 5"],poll_interval_seconds=5,idle_seconds=20,user_confirmed=True)
    store.update(task["id"],state="done")
    url="https://chatgpt.com/c/12345678-1234-1234-1234-123456789abc"
    log.bind_mcp_url(chat,url)
    assert session_status(svc,chat)["worker_identity"]["verified"]
    s=svc.configure(chat,s["revision"],automatic_feedback=True)
    s=svc.configure_status_requests(chat,s["revision"],url,True,continue_remaining=True)
    assert svc.status_request_grant(s)["continue_remaining"]
    report=simple.contract(s)["example"]
    report["mission_status"].update(completed=["deliverable-1"],remaining=["deliverable-2"])
    text="125 * 8 = 1000\n" + json.dumps(report)
    assert simple.arithmetic_evidence(s,text,report["mission_status"])==["deliverable-1"]
    assert not simple.arithmetic_evidence(s,"125 * 8 = 999",report["mission_status"])
    assert not simple.arithmetic_evidence(s,"125 * 8 = 1000.5",report["mission_status"])
    s=svc.configure(chat,s["revision"],automatic_feedback=False)
    assert not svc.status_request_grant(s)


def test_simple_stage14_status_only_then_continuation(tmp_path, monkeypatch):
    import time
    from hub.store import Store
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2 import supervisor_simple as simple
    store=Store(tmp_path/"stage14-transition.sqlite3")
    chats=Conversations(store)
    chat=chats.create(chats.project(str(tmp_path))["id"])["id"]
    log=BridgeTranscript(store)
    goal="Calculate 125 * 8 and 240 * 5"
    log.append(chat,"user","user_to_chatgpt",goal,key="mcp-message:original")
    task=chats.submit(chat,goal,"inspect","stage14-transition-anchor")
    svc=Supervisor(store)
    s=svc.provision(chat,request_message_id=log.list(chat)[0]["id"],supervision_mode="simple",
        deliverables=["125 * 8","240 * 5"],idle_seconds=10,user_confirmed=True)
    assert s["task_id"]==task["id"]
    store.update(task["id"],state="done")
    url="https://chatgpt.com/c/12345678-1234-1234-1234-123456789abc"
    log.bind_mcp_url(chat,url)
    s=svc.configure(chat,s["revision"],automatic_feedback=True)
    s=svc.configure_status_requests(chat,s["revision"],url,True,continue_remaining=True)
    identity=svc.status_request_identity(s,url)
    delivery={"objective":identity,"receipt":"question","continue_remaining":False,"completed_before":["deliverable-1"]}
    session={"chat_id":chat,"last_status_advisory_objective":identity,"last_status_advisory_receipt":"question",
        "last_status_advisory_reply":"initial","last_status_advisory_response":"answer","simple_deliveries":[delivery]}
    log.save_session(session)
    report=simple.contract(s)["example"]["mission_status"]
    report.update(completed=["deliverable-1"],remaining=["deliverable-2"])
    s={**s,"simple_report":{"report":report,"source":"browser","reply_id":"answer","basis":svc.worker_report_basis(s)}}
    monkeypatch.setattr(svc,"current_worker_activity",lambda _:{"remote_state":"idle","reply_id":"answer","changed_at":time.time()-30})
    monkeypatch.setattr(svc,"worker_observation",lambda _:{"remote_state":"idle","phase":"report_observed","reply_id":"answer","request_id":"question"})
    monkeypatch.setattr(svc,"local_activity",lambda *a,**k:{"idle_threshold_reached":True})
    assert simple.stage(svc,s)=="status_due"
    delivery["continue_remaining"]=True
    log.save_session(session)
    assert simple.stage(svc,s)=="observe"  # no progress after continuation
    delivery["completed_before"]=[]
    log.save_session(session)
    assert simple.stage(svc,s)=="status_due"
    s["simple_report"]["source"]="mcp"
    assert simple.stage(svc,s)=="observe"  # no browser-correlated answer


def test_simple_stage14_rc39_keyless_identity_and_anchor(tmp_path,monkeypatch):
    import asyncio,json
    from types import SimpleNamespace
    import pytest
    import hub.app as module
    import hub.mcp_gateway as gateway
    from hub.store import Store,Conflict
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    from hub.agent_runtime_v2.supervisor_sessions import session_status
    store=Store(tmp_path/"rc39.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    log=BridgeTranscript(store)
    svc=Supervisor(store)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=log,state={},supervisor=svc),raising=False)
    async def local(path,data=None,**kw):
        assert path=="/api/mcp/conversation-message"
        return await module.mcp_conversation_message(module.MCPConversationMessage(**data))
    monkeypatch.setattr(gateway,"local",local)
    async def run():
        first=await gateway.sync_conversation_message(project,"chatgpt:opaque-rc39","original","Calculate 125 * 8")
        chat=first["chat_id"]
        coords=first["identity_report_context"]
        parent=coords["parent_message_id"]
        assert coords["local_chat_id"]==chat
        s=svc.provision(chat,request_message_id=parent,supervision_mode="simple",user_confirmed=True)
        task=store.get(s["task_id"])
        assert json.loads(task["result"])["execution_performed"] is False
        assert not store.actions(task["id"])
        assert svc.provision(chat,supervision_mode="simple",user_confirmed=True)["task_id"]==task["id"]
        assert len(svc.tasks(chat))==1
        assert session_status(svc,chat)["identity_resolution"]=="identity_report_required"
        envelope={"conversation_identity":{"provider":"chatgpt","conversation_id":None,"project_id":None,
            "conversation_url":None,"local_chat_id":None,"source":None,"available":False}}
        kwargs=dict(project_id=project,local_chat_id=chat,parent_message_id=parent,speaker="chatgpt")
        absent=await gateway.sync_conversation_message(**kwargs,message_id="identity-unavailable",text=json.dumps(envelope))
        assert absent["conversation_url"] is None
        assert session_status(svc,chat)["identity_resolution"]=="client_identity_unavailable"
        url="https://chatgpt.com/c/actual-reported-rc39"
        envelope["conversation_identity"].update(conversation_id="actual-reported-rc39",conversation_url=url,local_chat_id=chat,source="observed",available=True)
        reply=await gateway.sync_conversation_message(**kwargs,message_id="identity-report",text=json.dumps(envelope))
        assert reply["chat_id"]==chat and reply["conversation_identity"]["candidate_url"]==url
        assert not reply["conversation_identity"]["verified"] and not log.remote(chat)
        assert session_status(svc,chat)["identity_resolution"]=="candidate_requires_owner_confirmation"
        assert len(chats.inventory()["chats"])==1
        with pytest.raises(Conflict):
            await gateway.sync_conversation_message(**kwargs,message_id="identity-bad",text=json.dumps(envelope),conversation_url=url)
        with pytest.raises(Conflict):
            await gateway.sync_conversation_message(**{**kwargs,"parent_message_id":"wrong"},message_id="bad-parent",text=json.dumps(envelope))
        with pytest.raises(Conflict):
            await module.execution_supervision_worker_connect(chat,module.SupervisorWorkerConnect(request_id="rc39-candidate",expected_url=url,user_confirmed=True),
                SimpleNamespace(headers={"x-hub-key":"fixture"},cookies={}))
        assert not log.remote(chat)
        log.bind_mcp_url(chat,url)  # fixture only: independent owner-confirmed binding
        s=svc.read(chat)
        s=svc.configure(chat,s["revision"],automatic_feedback=True)
        assert module.supervision_view(chat)["connection"]["feedback_authorized"]
        assert not session_status(svc,chat)["automatic_status_requests"]
    asyncio.run(run())


def test_simple_stage14_rc40_protected_activate(tmp_path,monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import pytest
    import hub.app as module
    from hub.store import Store,Conflict
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    store=Store(tmp_path/"rc40.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project,conversation_key="chatgpt:rc40-fixture")["id"]
    log=BridgeTranscript(store)
    log.configure(chat,transport="mcp")
    log.append(chat,"user","user_to_chatgpt","Calculate two values",key="mcp-message:original")
    svc=Supervisor(store)
    state=svc.provision(chat,request_message_id=log.list(chat)[0]["id"],supervision_mode="simple",
                        deliverables=["first","second"],user_confirmed=True)
    url="https://chatgpt.com/c/rc40-exact"
    target="exact-tab"
    attempts=[]
    ready=False
    browser=SimpleNamespace()
    async def inventory():
        return {"tabs":[{"id":target,"url":url,"title":"Exact fixture"}]}
    browser.identity_inventory=inventory
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=log,supervisor=svc,
        state={},bridge=SimpleNamespace(browser=browser)),raising=False)
    async def connect(c,body,request):
        assert c==chat and body.expected_url==url and body.expected_target_id==target
        attempts.append(body.request_id)
        if not ready:return {"state":"observation_required","binding_verified":False,"remote_sent":False}
        log.bind_mcp_url(chat,url)  # fixture for successful exact browser binding
        return {"state":"observed","binding_verified":True,"remote_sent":False}
    monkeypatch.setattr(module,"execution_supervision_worker_connect",connect)
    owner=SimpleNamespace(headers={"origin":next(iter(module.ALLOWED_ORIGINS))},cookies={"hub_session":module.TOKEN})
    untrusted=SimpleNamespace(headers={"x-hub-key":"fixture"},cookies={})
    body=module.SimpleSupervisorActivation(expected_revision=state["revision"],expected_url=url,
        expected_target_id=target,continue_remaining=True,user_confirmed=True)
    async def run():
        nonlocal ready
        tabs=await module.chat_connection_tabs(chat)
        assert tabs["items"]==[{"id":target,"url":url,"title":"Exact fixture"}]
        with pytest.raises(Conflict):
            await module.execution_supervision_simple_activate(chat,body,untrusted)
        with pytest.raises(Conflict):
            await module.execution_supervision_simple_activate(chat,body.model_copy(update={"expected_target_id":None}),owner)
        with pytest.raises(Conflict):
            await module.execution_supervision_simple_activate(chat,body.model_copy(update={"expected_revision":state["revision"]+1}),owner)
        assert attempts==[]
        blocked=await module.execution_supervision_simple_activate(chat,body,owner)
        assert not blocked["activation_granted"] and not svc.status_request_grant(svc.read(chat))
        assert not svc.read(chat)["automatic_feedback"]
        ready=True
        result=await module.execution_supervision_simple_activate(chat,body,owner)
        assert result["activation_granted"] and result["automatic_status_requests"] and result["continuation_authorized"]
        assert result["remote_sent"] is False
        assert attempts[0]==attempts[1]
        assert log.remote(chat)==url and svc.status_request_grant(svc.read(chat))["continue_remaining"]
    asyncio.run(run())


def test_simple_stage14_rc41_receive_worker_url_at_provision(tmp_path,monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import pytest
    import hub.app as module
    import hub.mcp_gateway as gateway
    from hub.store import Store,Conflict
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    store=Store(tmp_path/"rc41.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    log=BridgeTranscript(store)
    svc=Supervisor(store)
    monkeypatch.setattr(module,"store",store)
    monkeypatch.setattr(module.app.state,"bridge",SimpleNamespace(transcript=log,state={},supervisor=svc),raising=False)
    async def local(path,data=None,**kw):
        if path=="/api/mcp/conversation-message":
            return await module.mcp_conversation_message(module.MCPConversationMessage(**data))
        chat=path.split("/")[3]
        assert path.endswith("/supervision/provision")
        return await module.execution_supervision_provision(chat,module.ExecutionSupervisionProvision(**data))
    monkeypatch.setattr(gateway,"local",local)
    async def run():
        first=await gateway.sync_conversation_message(project,"chatgpt:rc41-opaque","original","Calculate a value")
        chat=first["chat_id"]
        parent=first["identity_report_context"]["parent_message_id"]
        url="https://chatgpt.com/g/g-p-example/c/rc41-worker"
        kwargs=dict(chat_id=chat,request_message_id=parent,supervision_mode="simple",user_confirmed=True)
        result=await gateway.execution_supervisor_provision(**kwargs,expected_url=url)
        assert result["worker_url_received"] and result["worker_received_url"]==url
        assert result["worker_received_url_source"]=="mcp_provision"
        assert not result["worker_received_url_verified"] and result["worker_chat_url"] is None
        assert result["worker_identity"]["candidate_url"]==url
        assert result["identity_exchange"]["worker"]["candidate_url"]==url
        assert not result["automatic_status_requests"] and not result["automatic_continuation"] and not result["remote_sent"]
        assert svc.read(chat)["simple_received_worker_url"]==url and log.remote(chat) is None
        again=await gateway.execution_supervisor_provision(**kwargs,expected_url=url)
        assert again["supervisor_id"]==result["supervisor_id"] and again["revision"]==result["revision"]
        with pytest.raises(Conflict):
            await gateway.execution_supervisor_provision(**kwargs,expected_url="https://chatgpt.com/c/another")
        other=await gateway.sync_conversation_message(project,"chatgpt:rc41-other","original","Another task")
        other_id=other["chat_id"]
        log.bind_mcp_url(other_id,"https://chatgpt.com/c/linked-other")
        with pytest.raises(Conflict):
            await gateway.execution_supervisor_provision(**kwargs,expected_url="https://chatgpt.com/c/linked-other")
        fresh=await module.execution_supervision_session(chat)
        assert fresh["worker_received_url"]==url and not fresh["worker_received_url_verified"]
        assert not log.remote(chat)
        # Independent client metadata arrives through the original saved key.
        await gateway.sync_conversation_message(project,"chatgpt:rc41-opaque","next","Continue",conversation_url=url)
        linked=await module.execution_supervision_session(chat)
        assert linked["worker_received_url"]==url and linked["worker_chat_url"]==url
        assert linked["worker_received_url_verified"] and not linked["remote_sent"]
    asyncio.run(run())


def test_simple_stage14_rc42_connect_only(tmp_path,monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import pytest
    import hub.app as module
    import hub.mcp_gateway as gateway
    import hub.desktop_runtime as desktop
    from hub.store import Store,Conflict
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    store=Store(tmp_path/"rc42.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project,conversation_key="chatgpt:rc42-fixture")["id"]
    log=BridgeTranscript(store)
    log.configure(chat,transport="mcp")
    log.append(chat,"user","user_to_chatgpt","Connect only",key="mcp-message:original")
    svc=Supervisor(store)
    url="https://chatgpt.com/c/rc42-worker"
    state=svc.provision(chat,request_message_id=log.list(chat)[0]["id"],supervision_mode="simple",
                        expected_url=url,user_confirmed=True)
    target="exact-tab"
    calls=[]
    async def inventory():
        calls.append("inventory")
        return {"tabs":[{"id":target,"url":url}]}
    async def observe(urls):
        assert urls=={url}
        return {url:{"composer":True}}
    async def new_tab(*args,**kwargs):
        raise AssertionError("Existing target must be reused")
    browser=SimpleNamespace(identity_inventory=inventory,observe_linked_conversations=observe,new_tab=new_tab)
    inner=SimpleNamespace(browser=browser,pending=None,bound_url=None)
    bridge=SimpleNamespace(transcript=log,supervisor=svc,state={},bridge=inner)
    async def select(c,**kwargs):
        assert c==chat and kwargs=={"feedback_only":True,"existing_only":True}
        bridge.state["chat_id"]=c
        inner.bound_url=url
    async def read():
        return {"url":url,"composer":True}
    bridge.select_context=select
    inner.read=read
    monkeypatch.setattr(module.app.state,"bridge",bridge,raising=False)
    monkeypatch.setattr(module,"engine",SimpleNamespace(lock=asyncio.Lock(),jobs={}))
    monkeypatch.setattr(desktop,"open_desktop",lambda *_:{"ready":True})
    owner=SimpleNamespace(headers={"origin":next(iter(module.ALLOWED_ORIGINS))},cookies={"hub_session":module.TOKEN})
    mcp=SimpleNamespace(headers={"x-hub-key":"fixture"},cookies={})
    body=module.SupervisorWorkerConnect(request_id="rc42-connect",expected_revision=state["revision"],user_confirmed=True)
    async def local(path,data=None,timeout=15):
        try:
            return await module.execution_supervision_worker_connect(chat,module.SupervisorWorkerConnect(**data),mcp)
        except Conflict as exc:
            raise gateway.LocalStateConflict(str(exc))
    monkeypatch.setattr(gateway,"local",local)
    async def run():
        result=await gateway.execution_supervisor_worker_connect(chat,"rc42-connect",expected_url=url,user_confirmed=True)
        assert result["state"]=="owner_confirmation_required" and result["status_code"]==409
        assert not result["remote_sent"] and not result["binding_verified"]
        assert log.remote(chat) is None and calls==[]
        with pytest.raises(Conflict):
            await module.execution_supervision_worker_connect(chat,body.model_copy(update={"expected_revision":state["revision"]+1}),owner)
        assert calls==[]
        linked=await module.execution_supervision_worker_connect(chat,body,owner)
        assert linked["binding_verified"] and linked["worker_browser_ready"] and linked["state"]=="observed"
        assert not linked["opened"] and not linked["remote_sent"] and log.remote(chat)==url
        assert not svc.read(chat)["automatic_feedback"] and not svc.status_request_grant(svc.read(chat))
    asyncio.run(run())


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
