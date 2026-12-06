"""Stage 4 OAuth identity prerequisite; no live credentials or owner grants."""
import asyncio
import time

import pytest

from hub import mcp_auth as auth


@pytest.fixture
def connector(tmp_path, monkeypatch):
    monkeypatch.setattr(auth, "HOME", tmp_path)
    with auth.db() as conn:
        auth.put(conn, "grant", "subject-a", {"client_id": "client-a"}, time.time() + 600)
        token = auth.issue(conn, "client-a", "subject-a").access_token
    return token


def test_current_grant_resolves_without_owner_authority(connector):
    access = asyncio.run(auth.provider.load_access_token(connector))
    assert auth.authenticated_grant_identity(access) == {
        "subject": "subject-a", "client_id": "client-a"
    }
    assert not auth.authenticated_grant_identity(None)


@pytest.mark.parametrize("field,value", [
    ("subject", "different-subject"),
    ("client_id", "different-client"),
    ("scopes", ["other"]),
])
def test_substituted_context_rejected(connector, field, value):
    access = asyncio.run(auth.provider.load_access_token(connector))
    assert auth.authenticated_grant_identity(access.model_copy(update={field: value})) is None


def test_revocation_invalidates_existing_context(connector):
    access = asyncio.run(auth.provider.load_access_token(connector))
    asyncio.run(auth.provider.revoke_token(access))
    assert asyncio.run(auth.provider.load_access_token(connector)) is None
    assert auth.authenticated_grant_identity(access) is None


def test_mismatched_grant_client_rejected(connector):
    with auth.db() as conn:
        auth.put(conn, "grant", "subject-a", {"client_id": "different-client"}, time.time()+600)
    assert asyncio.run(auth.provider.load_access_token(connector)) is None
    with auth.db() as conn:
        with pytest.raises(auth.TokenError):
            auth.issue(conn, "client-a", "subject-a")


@pytest.mark.parametrize("field,value", [
    ("resource", "https://invalid.example/mcp"),
    ("scopes", ["other"]),
    ("expires_at", 1),
])
def test_invalid_persisted_access_record_rejected(connector, field, value):
    with auth.db() as conn:
        key = auth.digest(connector)
        data = auth.get(conn, "access", key)
        data[field] = value
        auth.put(conn, "access", key, data, time.time()+600)
    assert asyncio.run(auth.provider.load_access_token(connector)) is None