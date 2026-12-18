import asyncio
from hub import mcp_gateway as gateway

def test_sync_production_lifecycle_reuses_verified_and_guides_unbound(monkeypatch):
    identity={"verified":False,"conversation_url":None}
    correlation={"current_request_matched":True}
    async def local(path,data=None,**kw):
        assert path=="/api/mcp/conversation-message"
        return {"recorded":True,"conversation_identity":dict(identity),"mcp_session_correlation":dict(correlation)}
    monkeypatch.setattr(gateway,"local",local)
    monkeypatch.setattr(gateway,"_mcp_session_key",lambda ctx:"a"*64)
    r=asyncio.run(gateway.sync_conversation_message("b"*32,text="actual request"))
    assert r["locator_workflow"]["state"]=="NATIVE_EVIDENCE_REQUIRED"
    assert r["locator_workflow"]["production_tool"]=="mcp_conversation_locator"
    assert not r["locator_workflow"]["automatic_input"]
    correlation["current_request_matched"]=False
    r=asyncio.run(gateway.sync_conversation_message("b"*32,text="actual request"))
    assert r["locator_workflow"]["state"]=="SESSION_REQUIRED"
    identity.update(verified=True,conversation_url="https://chatgpt.com/c/fixture")
    r=asyncio.run(gateway.sync_conversation_message("b"*32,text="actual request"))
    assert r["locator_workflow"]["state"]=="VERIFIED"
    assert r["locator_workflow"]["url"]==identity["conversation_url"]
    assert not r["locator_workflow"]["authorization_granted"]

def test_production_locator_reuses_auth_and_candidate_fences(monkeypatch):
    calls=[]
    response={"status":"CONTENT_CORROBORATED_UNIQUE_CATALOG_CANDIDATE",
              "candidate":{"derived_direct_url":"https://chatgpt.com/c/fixture"},
              "identity_bound":False,"authorization_granted":False}
    async def local(path,data=None,**kw):
        calls.append((path,data))
        return response
    monkeypatch.setattr(gateway,"local",local)
    monkeypatch.setattr(gateway,"_mcp_session_key",lambda ctx:"a"*64)
    args=("b"*32,"c"*32,"d"*32,"e"*32,"distinctive exact mirrored phrase")
    r=asyncio.run(gateway.mcp_conversation_locator(*args))
    assert calls[0][0]=="/api/mcp/conversation-locator-test"
    assert calls[0][1]["mcp_session_key"]=="a"*64
    assert r["locator_state"]=="AWAITING_HUMAN_CONFIRMATION"
    assert r["confirmation_required"] and not r["identity_bound"]
    response.update(status="CATALOG_AMBIGUOUS",candidate=None)
    r=asyncio.run(gateway.mcp_conversation_locator(*args))
    assert r["locator_state"]=="BLOCKED" and r["candidate"] is None
    monkeypatch.setattr(gateway,"_mcp_session_key",lambda ctx:None)
    r=asyncio.run(gateway.mcp_conversation_locator(*args))
    assert r["status"]=="SESSION_REQUIRED" and len(calls)==2
