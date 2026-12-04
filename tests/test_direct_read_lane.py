"""Direct typed reads cannot starve behind unrelated developer/model work."""
import asyncio
import json
from hub.store import Store
from hub.conversations import Conversations
from hub.engine import Engine
from hub.development.commands import dispatch_native, dispatch
from hub.direct_read_lane import eligible


def test_direct_read_during_writer_preserves_policy_and_receipt(tmp_path, monkeypatch):
    store=Store(tmp_path/'lane.db')
    chats=Conversations(store)
    pid=chats.project(tmp_path)['id']
    chat=chats.create(pid)['id']
    other=chats.create(pid)['id']
    note=tmp_path/'note.txt';note.write_text('CONCURRENT_READ',encoding='utf-8')
    task=dispatch_native(store,chat,'lane-read-001','Read file','read_file',{'path':str(note)})
    shell=dispatch(store,other,'lane-shell-001','Shell','Write-Output OK',normal_direct=True)
    assert eligible(store,task['id']) and not eligible(store,shell['id'])
    calls=[]
    def check(*args,**kwargs):
        calls.append(args[1])
        return None
    monkeypatch.setattr('hub.owner_policy_adapter.check_native_action',check)
    engine=Engine(store)
    async def forbidden(*args,**kwargs):
        raise AssertionError('No model call allowed')
    monkeypatch.setattr(engine,'chat',forbidden)
    async def run():
        async with engine.lock:
            await asyncio.wait_for(engine.run(task['id']),10)
            assert engine.lock.locked()
            assert store.get(shell['id'])['state']=='queued'
    asyncio.run(run())
    observed=store.get(task['id'])
    assert observed['state']=='waiting_review',observed['result']
    assert json.loads(observed['result'])['execution_succeeded']
    actions=store.actions(task['id'])
    assert len(actions)==1 and 'CONCURRENT_READ' in str(actions[0]['result'])
    assert calls==['read_file']
    assert not engine.direct_read_jobs


def test_cancel_reader_does_not_stop_writer(tmp_path,monkeypatch):
    store=Store(tmp_path/'cancel.db');chats=Conversations(store)
    chat=chats.create(chats.project(tmp_path)['id'])['id']
    task=dispatch_native(store,chat,'lane-read-002','Read file','read_file',{'path':'note.txt'})
    engine=Engine(store)
    started=asyncio.Event()
    async def read(*args,**kwargs):
        started.set()
        await asyncio.Event().wait()
    async def forbidden_stop():
        raise AssertionError('Cancelling a read must not stop the shared writer')
    monkeypatch.setattr(engine.runner,'execute',read)
    monkeypatch.setattr(engine.runner,'stop',forbidden_stop)
    async def run():
        async with engine.lock:
            engine.enqueue(task['id'])
            await asyncio.wait_for(started.wait(),10)
            current=store.get(task['id'])
            await engine.control(task['id'],'cancel',current['revision'])
            assert engine.lock.locked()
    asyncio.run(run())
    assert store.get(task['id'])['state']=='cancelled'
    assert len(store.actions(task['id']))==1
    assert not engine.direct_read_jobs
