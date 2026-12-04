"""Handoff keeps task identity and rejects stale or unauthorized transfer."""
import json

import pytest

from hub.conversations import Conversations
from hub.store import Conflict, Store


@pytest.fixture
def handoff(tmp_path):
    store=Store(tmp_path/'hub.sqlite3')
    conversations=Conversations(store)
    project=conversations.project(tmp_path)
    source=conversations.create(project['id'])['id']
    target=conversations.create(project['id'])['id']
    task=store.create('continue same work',str(tmp_path),'inspect','handoff-test')
    task=store.update(task['id'],state='paused')
    with store.connect() as db:
        db.execute('INSERT INTO chat_tasks VALUES(?,?,?)',(source,task['id'],0))
    return store,conversations,source,target,task


def test_transfer_keeps_identity_events_and_idempotency(handoff):
    store,c,source,target,task=handoff
    prepared=c.handoff_prepare(source,target,[task['id']])
    with pytest.raises(Conflict):c.handoff_accept(source,target,prepared['handoff_id'],'wrong-token')
    accepted=c.handoff_accept(source,target,prepared['handoff_id'],prepared['token'])
    assert accepted['can_continue'] and accepted['task_ids']==[task['id']]
    assert c.handoff_accept(source,target,prepared['handoff_id'],prepared['token'])['idempotent']
    assert not c.get(source)['turns']
    assert c.get(target)['turns'][0]['id']==task['id']
    assert store.get(task['id'])['revision']==task['revision']
    assert [e['kind'] for e in store.events(task['id'])][-2:]==['handoff_prepared','handoff_accepted']


def test_stale_pending_and_active_writer_are_rejected(handoff):
    store,c,source,target,task=handoff
    prepared=c.handoff_prepare(source,target,[task['id']])
    store.update(task['id'],state='waiting_user')
    with pytest.raises(Conflict,match='stale'):c.handoff_accept(source,target,prepared['handoff_id'],prepared['token'])
    assert c.get(source)['turns'][0]['id']==task['id']
    c.handoff_cancel(source,target,prepared['handoff_id'])
    with store.connect() as db:
        db.execute('INSERT INTO actions(id,task_id,tool,args,state,created) VALUES(?,?,?,?,?,?)',
                   ('pending',task['id'],'write_file','{}','pending','now'))
    with pytest.raises(Conflict,match='pending'):c.handoff_prepare(source,target,[task['id']])
    with store.connect() as db:db.execute('DELETE FROM actions WHERE id=?',('pending',))
    store.update(task['id'],state='running')
    with pytest.raises(Conflict,match='active writer'):c.handoff_prepare(source,target,[task['id']])


def test_other_project_and_duplicate_preparation_rejected(handoff,tmp_path):
    store,c,source,target,task=handoff
    other_path=tmp_path/'other';other_path.mkdir()
    other=c.create(c.project(other_path)['id'])['id']
    with pytest.raises(Conflict,match='same project'):c.handoff_prepare(source,other,[task['id']])
    c.handoff_prepare(source,target,[task['id']])
    with pytest.raises(Conflict,match='already prepared'):c.handoff_prepare(source,target,[task['id']])
