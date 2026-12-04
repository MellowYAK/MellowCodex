"""Native MellowCodex cross-chat continuation, with no project-specific index."""
import pytest

from hub.conversations import Conversations
from hub.store import Store, Conflict
from hub.task_lifecycle import bound
from hub.progress_guard import stalled_reads


def test_native_handoff_reconciles_stale_preparation_and_fences_old_chat(tmp_path):
    store = Store(tmp_path/'native.sqlite3')
    chats = Conversations(store)
    project = chats.project(tmp_path)['id']
    source, target, final = [chats.create(project)['id'] for _ in range(3)]
    task = store.create('continue native work',str(tmp_path),'inspect','native-handoff')
    tid = task['id']
    task = store.update(tid,state='paused')
    with store.connect() as db:
        db.execute('INSERT INTO chat_tasks VALUES(?,?,?)',(source,tid,0))
    stale = chats.handoff_prepare(source,target,[tid])
    task = store.update(tid,state='waiting_user')
    ready = chats.handoff_prepare(source,target,[tid])
    with pytest.raises(Conflict):
        chats.handoff_accept(source,target,stale['handoff_id'],stale['token'])
    assert chats.handoff_accept(source,target,ready['handoff_id'],ready['token'])['can_continue']
    assert bound(store,target,tid)['revision'] == task['revision']
    with pytest.raises(Conflict):
        bound(store,source,tid)
    assert chats.handoff_accept(source,target,ready['handoff_id'],ready['token'])['idempotent']
    second = chats.handoff_prepare(target,final,[tid])
    chats.handoff_accept(target,final,second['handoff_id'],second['token'])
    with pytest.raises(Conflict,match='no longer owns'):
        chats.handoff_accept(source,target,ready['handoff_id'],ready['token'])
    assert bound(store,final,tid)['state'] == 'waiting_user'
    assert 'handoff_stale_reconciled' in [event['kind'] for event in store.events(tid)]


def test_native_accept_checks_project_again(tmp_path):
    store = Store(tmp_path/'native.sqlite3')
    chats = Conversations(store)
    project = chats.project(tmp_path)['id']
    source,target = [chats.create(project)['id'] for _ in range(2)]
    task = store.create('native work',str(tmp_path),'inspect','scope-handoff')
    tid=task['id']
    store.update(tid,state='paused')
    with store.connect() as db:
        db.execute('INSERT INTO chat_tasks VALUES(?,?,?)',(source,tid,0))
    ready=chats.handoff_prepare(source,target,[tid])
    other=tmp_path/'other';other.mkdir()
    chats.bind_project(target,other)
    with pytest.raises(Conflict,match='same project'):
        chats.handoff_accept(source,target,ready['handoff_id'],ready['token'])
    assert bound(store,source,tid)['id']==tid


def test_candidate_read_loop_returns_to_director():
    actions=[dict(id=str(i),tool='candidate_diff',args={'candidate_id':'c'},
                  state='complete',result={'candidate_id':'c','revision':0,'files':[]})
             for i in range(6)]
    assert stalled_reads(actions)['consecutive_redundant_reads']==5
    actions.append(dict(id='new',tool='candidate_diff',args={'candidate_id':'c'},
                        state='complete',result={'candidate_id':'c','revision':1,'files':['a']}))
    assert stalled_reads(actions) is None
