"""Stage 5: actual watcher scheduling and local evidence boundaries."""
import asyncio
from types import SimpleNamespace

import pytest

from hub.bridge_controller import BridgeController
from test_supervisor_service import setup, reviewed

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
