import sys
from dataclasses import replace
import pytest
from hub.ssh_allow import SSHServer, fingerprint_sha256, utc_now
from hub.ssh_vault import SSHCredentialVault, SSHVaultError, WindowsUserDPAPI

class FixtureStore:
    # Isolated development fixture only, not a production protected store.
    def __init__(self): self.items = {}
    def put(self, ref, sealed): self.items[ref] = sealed
    def get(self, ref): return self.items[ref]
    def delete(self, ref): del self.items[ref]

def entry():
    return SSHServer("test", "Test", "localhost", "user", "password", "a"*32,
                     utc_now(), fingerprint=fingerprint_sha256(b"fixture"), enabled=True)

@pytest.mark.skipif(sys.platform != "win32", reason="Windows user DPAPI")
def test_real_windows_dpapi_roundtrip_and_wrong_blob():
    # Non-secret fixture input. Real Windows API, no network or persistent vault.
    payload = b"fixture-only-not-a-real-secret"
    sealed = WindowsUserDPAPI.seal(payload)
    assert isinstance(sealed, bytes) and payload not in sealed
    assert WindowsUserDPAPI.unseal(sealed) == payload
    with pytest.raises(SSHVaultError, match="credential_decryption_failed"):
        WindowsUserDPAPI.unseal(b"invalid-ciphertext")

@pytest.mark.skipif(sys.platform != "win32", reason="Windows user DPAPI")
def test_vault_authenticates_without_returning_secret():
    record = entry()
    store = FixtureStore()
    vault = SSHCredentialVault(store)
    password = "test-fixture-not-real"
    vault.owner_enroll_password(record.credential_ref, password)
    assert password.encode() not in store.items[record.credential_ref]
    class Transport:
        def auth_password(self, username, value, fallback):
            assert username == record.username and value == password and not fallback
    assert vault.authenticate_local(Transport(), record) is None
    with pytest.raises(SSHVaultError, match="credential_method_mismatch"):
        vault.authenticate_local(Transport(), replace(record, authentication="key"))
    vault.owner_delete(record.credential_ref)
    assert not store.items

def test_bad_reference_and_storage_failure():
    class FailingStore(FixtureStore):
        def get(self, ref): raise RuntimeError("fixture-sensitive-text")
    vault = SSHCredentialVault(FailingStore())
    with pytest.raises(SSHVaultError, match="invalid_credential_reference"):
        vault.owner_enroll_password("../bad", "fixture")
    with pytest.raises(SSHVaultError, match="^credential_authentication_failed$") as failure:
        vault.authenticate_local(object(), entry())
    assert "fixture-sensitive-text" not in str(failure.value)
