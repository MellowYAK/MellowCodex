from types import SimpleNamespace
import pytest
from hub.ssh_allow import SSHAllowStore, SSHServer, fingerprint_sha256, utc_now
from hub.ssh_transport import (ConnectionContext, SSHConnectionError, connect_verified,
                               authenticate_password, authenticate_key)

class Socket:
    def __init__(self): self.closed = False
    def close(self): self.closed = True

class Transport:
    def __init__(self, blob):
        self.blob, self.closed, self.authed = blob, False, False
    def start_client(self, timeout): pass
    def get_remote_server_key(self): return SimpleNamespace(asbytes=lambda: self.blob)
    def is_authenticated(self): return self.authed
    def is_active(self): return not self.closed
    def auth_password(self, username, password, fallback):
        assert not fallback
        self.authed = password == "test-fixture"
        if not self.authed: raise RuntimeError(password)
    def auth_publickey(self, username, key): self.authed = key is not None
    def close(self): self.closed = True

@pytest.fixture
def setup(tmp_path):
    store = SSHAllowStore(tmp_path)
    store.owner_save(SSHServer("relay", "Relay", "localhost", "user", "password",
                               "a"*32, utc_now(), fingerprint=fingerprint_sha256(b"pinned"),
                               enabled=True))
    context = ConnectionContext("chat", "task", 1, "action")
    sock = Socket()
    transport = Transport(b"pinned")
    return store, context, sock, transport

def run(setup, auth, **options):
    store, context, sock, transport = setup
    args = dict(authorize=lambda **kw: SimpleNamespace(allowed=True, admission_verified=True),
                socket_factory=lambda *a, **kw: sock, transport_factory=lambda _: transport)
    args.update(options)
    return connect_verified(store, "relay", context, auth, **args)

def test_password_after_pinned_host(setup):
    transport = run(setup, lambda t, s: authenticate_password(t, s.username, "test-fixture"))
    assert transport.authed and not transport.closed
    assert setup[0].resolve_enabled("relay").last_connected_at

def test_key_authentication_helper(setup):
    transport = run(setup, lambda t, s: authenticate_key(t, s.username, object()))
    assert transport.authed

def test_changed_host_never_loads_credentials(setup):
    setup[3].blob = b"changed"
    calls = []
    with pytest.raises(SSHConnectionError, match="host_key_changed"):
        run(setup, lambda *args: calls.append(args))
    assert calls == [] and setup[2].closed and setup[3].closed

def test_denied_before_network_or_secret(setup):
    def forbidden(*args, **kw):
        pytest.fail("denied action touched network or secret provider")
    with pytest.raises(SSHConnectionError, match="native_task_admission_required"):
        run(setup, forbidden, authorize=lambda **kw: SimpleNamespace(allowed=False, admission_verified=True),
            socket_factory=forbidden)
    with pytest.raises(SSHConnectionError, match="native_task_admission_required"):
        run(setup, forbidden, authorize=lambda **kw: SimpleNamespace(allowed=True, admission_verified=False),
            socket_factory=forbidden)

def test_auth_error_redacts_secret(setup):
    with pytest.raises(SSHConnectionError, match="^authentication_failed$") as failure:
        run(setup, lambda t, s: authenticate_password(t, s.username, "fixture-wrong-secret"))
    assert "fixture-wrong-secret" not in str(failure.value)
    assert setup[2].closed and setup[3].closed

def test_revocation_during_connect_fails_closed(setup):
    def auth(t, s):
        setup[0].owner_revoke(s.id)
        t.authed = True
    with pytest.raises(SSHConnectionError, match="server_not_authorized"):
        run(setup, auth)
    assert setup[2].closed and setup[3].closed
