"""Regression for mode-correct task blockers and recovery hints."""
import asyncio
import json
import pytest
from hub.store import Store, Conflict
from hub import mcp_gateway as gateway
from test_selfdevelop_mcp_blocker import FakeClient


def test_normal_direct_review_blocker_preserves_actual_id_and_revision(tmp_path):
    from hub.conversations import Conversations
    from hub.development.commands import dispatch
    store=Store(tmp_path/'normal.sqlite3')
    chats=Conversations(store)
    chat=chats.create(chats.project(tmp_path)['id'])['id']
    first=dispatch(store,chat,'normal-first-001','Inspect','Write-Output hello',normal_direct=True)
    first=store.update(first['id'],expected=first['revision'],state='waiting_review')
    with pytest.raises(Conflict) as exc:
        dispatch(store,chat,'normal-second-002','Next','Write-Output next',normal_direct=True)
    blocker=json.loads(str(exc.value))
    assert blocker['code']=='normal_direct_blocked'
    assert blocker['chat_mode']=='normal'
    assert blocker['blocking_task_id']==first['id']
    assert blocker['revision']==first['revision']
    assert blocker['state']=='waiting_review'
    assert 'task_review' in blocker['required_action']
    assert 'selfdevelop_review' not in blocker['required_action']
    assert blocker['automatic_replay_permitted'] is False
    with store.connect() as db:
        assert db.execute('SELECT COUNT(*) FROM tasks').fetchone()[0]==1
    # Fixture terminal state models the completed normal review. No review gate
    # is bypassed by production code; the actual review endpoint is unchanged.
    store.update(first['id'],expected=first['revision'],state='done')
    second=dispatch(store,chat,'normal-second-002','Next','Write-Output next',normal_direct=True)
    assert second['id']!=first['id']
    assert dispatch(store,chat,'normal-second-002','Next','Write-Output next',normal_direct=True)['id']==second['id']


def test_normal_pending_effect_takes_priority_over_review(tmp_path):
    from hub.conversations import Conversations
    from hub.development.commands import dispatch
    store=Store(tmp_path/'pending.sqlite3')
    chats=Conversations(store)
    chat=chats.create(chats.project(tmp_path)['id'])['id']
    first=dispatch(store,chat,'normal-pending-001','Inspect','Write-Output hello',normal_direct=True)
    first=store.update(first['id'],expected=first['revision'],state='waiting_review')
    action=store.begin_action(first['id'],'run_shell',{'command':'fixture'})
    with pytest.raises(Conflict) as exc:
        dispatch(store,chat,'normal-pending-002','Next','Write-Output next',normal_direct=True)
    blocker=json.loads(str(exc.value))
    assert blocker['code']=='normal_direct_blocked'
    assert blocker['pending_action_id']==action
    assert 'reconcile_task_action' in blocker['required_action']
    assert 'never replay' in blocker['required_action']
    assert blocker['automatic_replay_permitted'] is False


@pytest.mark.parametrize('tool', ['direct_command','direct_action'])
@pytest.mark.parametrize('pending', [False, True])
def test_normal_mcp_blocker_roundtrip_keeps_exact_identity(monkeypatch, tmp_path, tool, pending):
    (tmp_path/'hub.key').write_text('local-test-key', encoding='utf-8')
    monkeypatch.setattr(gateway,'STATE',tmp_path)
    detail={'code':'normal_direct_blocked','chat_mode':'normal',
            'blocking_task_id':'a'*32,'state':'waiting_review','revision':17,
            'reason':'Prior normal task is not terminal',
            'required_action':'Read get_action_log, then task_review with the current revision',
            'automatic_replay_permitted':False}
    if pending:
        detail['pending_action_id']='c'*32
        detail['required_action']='Reconcile after executor ends; never replay'
    monkeypatch.setattr(gateway.httpx,'AsyncClient',lambda **kwargs:FakeClient(json.dumps(detail)))
    args={'chat_id':'b'*32,'request_id':'normal-smoke','instruction':'Inspect'}
    args.update({'command':'Write-Output fixture'} if tool=='direct_command' else {'tool':'list_files','arguments':{}})
    result=asyncio.run(getattr(gateway,tool)(**args))
    assert result['state']=='blocked' and result['status_code']==409
    assert result['blocking_task_id']=='a'*32
    assert result['blocking_revision']==17 and result['blocking_state']=='waiting_review'
    assert result['blocker']==detail
    assert result['inspect_calls'][0]['arguments']=={'task_id':'a'*32}
    assert result['automatic_replay_permitted'] is False
    if pending:
        assert 'review_target' not in result
    else:
        assert result['review_target']=={'tool':'task_review','task_id':'a'*32,
                                         'expected_revision':17,'requires_evidence_review':True}


def test_wait_review_exposes_exact_revision_without_approval(monkeypatch):
    async def read(task_id):
        return {'task':{'id':task_id,'state':'waiting_review','revision':13,'result':''},'status':{}}
    monkeypatch.setattr(gateway,'get_task',read)
    result=asyncio.run(gateway.wait_for_task('d'*32))
    assert result['review_target']['task_id']=='d'*32
    assert result['review_target']['expected_revision']==13
    assert result['review_target']['requires_evidence_review'] is True
    assert 'task_review' in result['next_action']
    assert 'Do not submit another task' in result['next_action']
