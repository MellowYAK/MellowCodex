"""Isolated Stage 4.3 connector pairing; no live owner authorization."""
import asyncio
import json
import time
from types import SimpleNamespace

import pytest

from hub import mcp_auth as auth
from hub import mcp_gateway as gateway


def run(coro):
    return asyncio.run(coro)


@pytest.fixture
def grants(tmp_path, monkeypatch):
    monkeypatch.setattr(auth, "HOME", tmp_path)
    with auth.db() as c:
        for subject, client in (("subject-a", "client-a"), ("subject-b", "client-a"), ("subject-c", "client-b")):
            auth.put(c, "grant", subject, {"client_id":client}, time.time()+600)
        a=auth.issue(c,"client-a","subject-a")
        b=auth.issue(c,"client-a","subject-b")
        c_token=auth.issue(c,"client-b","subject-c")
    return a,b,c_token


def test_refresh_preserves_pairing(grants):
    a,_,_=grants
    original=run(auth.provider.load_access_token(a.access_token))
    refresh=run(auth.provider.load_refresh_token(SimpleNamespace(client_id="client-a"),a.refresh_token))
    renewed=run(auth.provider.exchange_refresh_token(SimpleNamespace(client_id="client-a"),refresh,[auth.SCOPE]))
    second=run(auth.provider.load_access_token(renewed.access_token))
    assert original.token != second.token
    assert auth.authenticated_connector_fingerprint(original)==auth.authenticated_connector_fingerprint(second)
    assert len(auth.authenticated_connector_fingerprint(second))==64


def test_other_grants_are_distinct(grants):
    fingerprints=[auth.authenticated_connector_fingerprint(run(auth.provider.load_access_token(g.access_token))) for g in grants]
    assert len(set(fingerprints))==3


def test_revocation_invalidates_pairing(grants):
    a,_,_=grants
    access=run(auth.provider.load_access_token(a.access_token))
    run(auth.provider.revoke_token(access))
    assert auth.authenticated_connector_fingerprint(access) is None


def test_substituted_identity_is_rejected(grants):
    a,_,_=grants
    access=run(auth.provider.load_access_token(a.access_token))
    assert auth.authenticated_connector_fingerprint(access.model_copy(update={"subject":"subject-b"})) is None


def test_read_only_gateway_contract(grants,monkeypatch):
    a,_,_=grants
    access=run(auth.provider.load_access_token(a.access_token))
    monkeypatch.setattr(gateway,"get_access_token",lambda:access)
    result=run(gateway.execution_supervisor_connector_identity())
    assert result=={"connector_authenticated":True,
                    "connector_fingerprint":auth.authenticated_connector_fingerprint(access),
                    "owner_identity_verified":False,"dispatch_authorized":False}
    serialized=json.dumps(result)
    assert a.access_token not in serialized and a.refresh_token not in serialized
    assert "subject-a" not in serialized and "client-a" not in serialized
    monkeypatch.setattr(gateway,"get_access_token",lambda:None)
    assert run(gateway.execution_supervisor_connector_identity())=={
        "connector_authenticated":False,"connector_fingerprint":None,
        "owner_identity_verified":False,"dispatch_authorized":False}
