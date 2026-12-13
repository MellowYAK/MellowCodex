from dataclasses import replace
import json
import pytest
from hub.ssh_allow import (SSHAllowError, SSHAllowStore, SSHServer, fingerprint_sha256,
                           normalize_host, verify_host_key, utc_now)

def server(**changes):
    fields = dict(id="relay", name="Relay", host="Relay.Example.org", username="root",
                  authentication="key", credential_ref="a"*32, added_at=utc_now(),
                  fingerprint=fingerprint_sha256(b"test host key"), enabled=True)
    fields.update(changes)
    return SSHServer(**fields)

def test_persistence_and_public_projection(tmp_path):
    store = SSHAllowStore(tmp_path)
    entry = server()
    store.owner_save(entry)
    assert SSHAllowStore(tmp_path).resolve_enabled("relay") == entry
    public = store.list_public()[0]
    assert public["host"] == "relay.example.org"
    assert "credential_ref" not in public
    assert "password" not in public and "private_key" not in public
    assert set(json.loads(store.path.read_text())["servers"][0]) == set(public) | {"credential_ref"}

def test_unknown_revoked_and_duplicate(tmp_path):
    store = SSHAllowStore(tmp_path)
    with pytest.raises(SSHAllowError, match="server_not_authorized"):
        store.resolve_enabled("relay")
    store.owner_save(server())
    with pytest.raises(SSHAllowError, match="duplicate_server"):
        store.owner_save(server(id="other"))
    store.owner_revoke("relay")
    with pytest.raises(SSHAllowError, match="server_not_authorized"):
        SSHAllowStore(tmp_path).resolve_enabled("relay")
    store.owner_remove("relay")
    assert store.list_public() == []

def test_host_key_fail_closed():
    entry = server()
    verify_host_key(entry.fingerprint, b"test host key")
    with pytest.raises(SSHAllowError, match="host_key_changed"):
        verify_host_key(entry.fingerprint, b"different")
    with pytest.raises(SSHAllowError, match="host_key_unapproved"):
        server(fingerprint=None)
    with pytest.raises(SSHAllowError, match="host_key_unapproved"):
        verify_host_key(None, b"test host key")

@pytest.mark.parametrize("host", ["https://example.org", "root@example.org", "example.org:22", "x y", "../host", "fe80::1%1"])
def test_invalid_host(host):
    with pytest.raises(SSHAllowError, match="invalid_host"):
        normalize_host(host)

def test_reject_secrets_and_corrupt_schema(tmp_path):
    store = SSHAllowStore(tmp_path)
    store.owner_save(server())
    data = json.loads(store.path.read_text())
    data["servers"][0]["password"] = "fixture-not-real"
    store.path.write_text(json.dumps(data))
    with pytest.raises(SSHAllowError, match="invalid_server_record"):
        store.list_public()
    with pytest.raises(SSHAllowError, match="invalid_credential_reference"):
        server(credential_ref="not-a-reference")

def test_connection_update_rejects_revocation(tmp_path):
    store = SSHAllowStore(tmp_path)
    entry = server()
    store.owner_save(entry)
    store.mark_connected(entry)
    current = store.resolve_enabled("relay")
    assert current.last_connected_at is not None
    store.owner_revoke("relay")
    with pytest.raises(SSHAllowError, match="server_authorization_changed"):
        store.mark_connected(current)
