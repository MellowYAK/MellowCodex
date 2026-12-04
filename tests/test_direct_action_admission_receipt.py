import asyncio
import pytest
from hub import mcp_gateway as gateway


@pytest.mark.parametrize('state', ['queued','running','waiting_review','done'])
def test_direct_action_returns_admission_without_waiting(monkeypatch, state):
    task_id='a'*32
    calls=[]
    async def local(path,data=None,**kwargs):
        calls.append((path,data))
        return {'id':task_id,'state':state,'revision':4,'result':'x'*100000}
    async def forbidden(*args,**kwargs):
        raise AssertionError('Admission must not wait for task diagnostics')
    monkeypatch.setattr(gateway,'local',local)
    monkeypatch.setattr(gateway,'wait_for_task',forbidden)
    monkeypatch.setattr(gateway,'get_task',forbidden)
    args={'path':'note.txt'}
    result=asyncio.run(gateway.direct_action('b'*32,'qa-direct-receipt-01','read note','read_file',args))
    assert len(calls)==1 and calls[0][1]['request_id']=='qa-direct-receipt-01'
    assert calls[0][1]['arguments']==args
    assert result['id']==task_id and result['state']==state
    assert result['task']=={'id':task_id,'state':state,'revision':4}
    assert result['receipt_type']=='durable_admission'
    assert result['model_inference'] is False
    assert 'get_task' in result['next_action']
    assert 'result' not in result['task']


def test_direct_action_preserves_admission_conflict(monkeypatch):
    async def local(*args,**kwargs):
        raise gateway.LocalStateConflict('Existing active task')
    monkeypatch.setattr(gateway,'local',local)
    result=asyncio.run(gateway.direct_action('b'*32,'qa-direct-receipt-02','read note','read_file',{'path':'note.txt'}))
    assert result['state']=='blocked' and result['status_code']==409
    assert 'receipt_type' not in result
