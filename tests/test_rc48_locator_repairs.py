import asyncio
from hub import mcp_gateway as gateway
from hub.preferences import save_input_mode,input_mode_conflict
from hub.development.guidance import ContextRead

def test_missing_message_id_is_generated_and_returned(monkeypatch):
    calls=[]
    async def local(path,data=None,**kw):
        assert path=='/api/mcp/conversation-message'
        calls.append(data)
        return {'recorded':True}
    monkeypatch.setattr(gateway,'local',local)
    monkeypatch.setattr(gateway,'_mcp_session_key',lambda ctx:'a'*64)
    first=asyncio.run(gateway.sync_conversation_message('b'*32,text='same text'))
    second=asyncio.run(gateway.sync_conversation_message('b'*32,text='same text'))
    assert first['message_id_generated'] is True
    assert first['client_message_id']==calls[0]['message_id']
    assert calls[0]['message_id'].startswith('mcp-auto:')
    assert calls[0]['message_id']!=calls[1]['message_id']
    asyncio.run(gateway.sync_conversation_message('b'*32,message_id=first['client_message_id'],text='same text'))
    assert calls[2]['message_id']==calls[0]['message_id']
    assert all(c['conversation_key'] is None and c['conversation_url'] is None for c in calls)

def test_native_admission_checks_physical_mode(monkeypatch,tmp_path):
    monkeypatch.setattr(gateway,'STATE',tmp_path)
    save_input_mode(tmp_path,'physical')
    calls=[]
    async def local(path,data=None,**kw):
        calls.append(data)
        return {'id':'c'*32,'state':'queued'}
    monkeypatch.setattr(gateway,'local',local)
    blocked=asyncio.run(gateway.direct_action('b'*32,'request-rc48-a','click','window_act',{}))
    assert blocked['code']=='input_mode_mismatch' and not blocked['input_sent']
    assert blocked['admission_attempted'] is False and not calls
    assert 'desktop_action' in blocked['suggested_route']
    allowed=asyncio.run(gateway.direct_action('b'*32,'request-rc48-b','click','desktop_action',{}))
    assert allowed['receipt_type']=='durable_admission' and len(calls)==1
    save_input_mode(tmp_path,'quiet')
    assert input_mode_conflict(tmp_path,'desktop_action')['suggested_route']==['window_inspect','window_act']
    assert input_mode_conflict(tmp_path,'focus_window')['input_sent'] is False
    assert input_mode_conflict(tmp_path,'window_act') is None
    save_input_mode(tmp_path,'auto')
    assert input_mode_conflict(tmp_path,'window_act') is None
    assert input_mode_conflict(tmp_path,'desktop_action') is None

def test_context_search_contract():
    assert ContextRead(operation='search',query='locator').call()==('context_search',{'query':'locator','limit':10})
    import pytest
    with pytest.raises(ValueError):
        ContextRead(operation='search',query='locator',offset=1).call()

def test_missing_id_real_endpoint_preserves_chat_and_retry(monkeypatch,tmp_path):
    from types import SimpleNamespace
    import hub.app as module
    from hub.store import Store
    from hub.conversations import Conversations
    from hub.bridge_transcript import BridgeTranscript
    from hub.agent_runtime_v2.supervisor_service import Supervisor
    store=Store(tmp_path/'rc48.sqlite3')
    chats=Conversations(store)
    project=chats.project(str(tmp_path))['id']
    log=BridgeTranscript(store)
    monkeypatch.setattr(module,'store',store)
    monkeypatch.setattr(module.app.state,'bridge',
                        SimpleNamespace(transcript=log,state={},supervisor=Supervisor(store)),raising=False)
    monkeypatch.setattr(gateway,'_mcp_session_key',lambda ctx:'a'*64)
    async def local(path,data=None,**kw):
        assert path=='/api/mcp/conversation-message'
        return await module.mcp_conversation_message(module.MCPConversationMessage(**data))
    monkeypatch.setattr(gateway,'local',local)
    first=asyncio.run(gateway.sync_conversation_message(project,text='real endpoint first'))
    assert first['recorded'] is True
    assert first['conversation_url'] is None
    again=asyncio.run(gateway.sync_conversation_message(project,message_id=first['client_message_id'],text='real endpoint first'))
    second=asyncio.run(gateway.sync_conversation_message(project,text='real endpoint first'))
    assert first['chat_id']==again['chat_id']==second['chat_id']
    assert first['client_message_id']!=second['client_message_id']
    assert len(chats.inventory()['chats'])==1
    assert not second['conversation_identity']['verified']
    assert not second['conversation_identity']['authorization_granted']
    with store.connect() as db:
        assert db.execute("SELECT count(*) FROM bridge_messages WHERE chat_id=? AND text=?", (first['chat_id'],'real endpoint first')).fetchone()[0]==2

def test_mode_race_at_executor_fails_before_input(monkeypatch,tmp_path):
    from hub import tools
    monkeypatch.setattr(tools,'STATE',tmp_path)
    save_input_mode(tmp_path,'physical')
    runner=tools.ToolRunner.__new__(tools.ToolRunner)
    runner.application_targets={}
    runner.enabled_tool_groups={}
    result=asyncio.run(runner.execute({'id':'a'*32,'mode':'desktop'},'window_act',{}))
    assert result['code']=='input_mode_mismatch'
    assert result['input_sent'] is False and result['effect_started'] is False
