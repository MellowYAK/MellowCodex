"""Read-only protected consent comparison; no live service or dispatch."""
import asyncio
import time

import pytest
from hub import owner_broker as broker, mcp_auth as auth, mcp_gateway as gateway

CHAT='a'*32
URL='https://chatgpt.com/c/test'
FP='b'*64

@pytest.mark.parametrize('response,matched,verified',[
    ({'ok':True,'server_identity_verified':True,'consent_matches':True,'dispatch_authorized':False},True,True),
    ({'ok':True,'server_identity_verified':True,'consent_matches':False,'dispatch_authorized':False},False,True),
    ({'ok':False},False,False),
    ({'ok':True,'server_identity_verified':False,'consent_matches':True,'dispatch_authorized':False},False,False),
    ({'ok':True,'server_identity_verified':True,'consent_matches':'true','dispatch_authorized':False},False,False),
    ({'ok':True,'server_identity_verified':True,'consent_matches':True,'dispatch_authorized':True},False,False),
])
def test_broker_response(monkeypatch,response,matched,verified):
    def call(request):
        assert request==dict(command='feedback_consent_match',chat_id=CHAT,target_url=URL,connector_fingerprint=FP,scope='status_advisory')
        return response
    monkeypatch.setattr(broker,'_call',call)
    assert broker.feedback_consent_match(CHAT,URL,FP)==dict(broker_verified=verified,consent_matches=matched,dispatch_authorized=False)

def test_bad_locator_no_ipc(monkeypatch):
    monkeypatch.setattr(broker,'_call',lambda **kw:pytest.fail('unexpected IPC'))
    assert not broker.feedback_consent_match(CHAT,URL+'?x=1',FP)['consent_matches']

@pytest.fixture
def access(tmp_path,monkeypatch):
    monkeypatch.setattr(auth,'HOME',tmp_path)
    with auth.db() as c:
        auth.put(c,'grant','subject',{'client_id':'client'},time.time()+600)
        t=auth.issue(c,'client','subject')
    return asyncio.run(auth.provider.load_access_token(t.access_token))

def test_gateway_uses_context(monkeypatch,access):
    monkeypatch.setattr(gateway,'get_access_token',lambda:access)
    def match(chat,url,fp):
        assert (chat,url,fp)==(CHAT,URL,auth.authenticated_connector_fingerprint(access))
        return dict(broker_verified=True,consent_matches=True,dispatch_authorized=False)
    monkeypatch.setattr(broker,'feedback_consent_match',match)
    assert asyncio.run(gateway.execution_supervisor_consent_status(CHAT,URL))==dict(broker_verified=True,consent_matches=True,dispatch_authorized=False,connector_authenticated=True)

def test_gateway_missing_context(monkeypatch):
    monkeypatch.setattr(gateway,'get_access_token',lambda:None)
    monkeypatch.setattr(broker,'feedback_consent_match',lambda *a:pytest.fail('unexpected IPC'))
    assert not asyncio.run(gateway.execution_supervisor_consent_status(CHAT,URL))['consent_matches']

def test_gateway_revocation_during_query(monkeypatch,access):
    monkeypatch.setattr(gateway,'get_access_token',lambda:access)
    def match(*args):
        asyncio.run(auth.provider.revoke_token(access))
        return dict(broker_verified=True,consent_matches=True,dispatch_authorized=False)
    monkeypatch.setattr(broker,'feedback_consent_match',match)
    result=asyncio.run(gateway.execution_supervisor_consent_status(CHAT,URL))
    assert not result['consent_matches'] and not result['connector_authenticated']


@pytest.mark.parametrize('digest,verified', [
    ('5d303edd6e749e1d025cf9f2ab844c19652d69f83ef1986c1f82ab2f4c55e7e2', True),
    ('95729ef0baffea9c47294c81c14e80e3a5b0478f91673e9ba1bb13aa27495fa3', True),
    ('0'*64, False),
])
def test_exact_transition_client_pins(tmp_path,monkeypatch,digest,verified):
    from types import SimpleNamespace
    client=tmp_path/'client.exe'
    client.write_bytes(b'fixture')
    monkeypatch.setattr(broker,'CLIENT',client)
    monkeypatch.setattr(broker.hashlib,'sha256',lambda data:SimpleNamespace(hexdigest=lambda:digest))
    calls=[]
    def run(*args,**kwargs):
        calls.append(args)
        return SimpleNamespace(returncode=0,stdout='{"ok":true,"server_identity_verified":true}')
    monkeypatch.setattr(broker.subprocess,'run',run)
    result=broker._call(chat_id=CHAT)
    assert result['ok'] is verified
    assert bool(calls) is verified
