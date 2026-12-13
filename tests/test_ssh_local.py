import sys
import pytest
from hub.ssh_allow import SSHAllowError, fingerprint_sha256
from hub.ssh_local import LocalSSHEnrollment, parse_local_password_line
from hub.ssh_vault import SSHVaultError

def test_parse_local_password():
    assert parse_local_password_line("root@example.org:fixture:with:colon") == (
        "root","example.org","fixture:with:colon")
    assert parse_local_password_line("user@[::1]:fixture") == ("user","::1","fixture")
    with pytest.raises(SSHAllowError, match="invalid_local_entry"):
        parse_local_password_line("not-an-account")

@pytest.mark.skipif(sys.platform != "win32", reason="Windows DPAPI and writer lock")
def test_native_enrollment_persists_only_ciphertext_and_metadata(tmp_path):
    service=LocalSSHEnrollment(tmp_path)
    fields=dict(name="Example",host="example.org",port=22,username="user",
                authentication="password",fingerprint=fingerprint_sha256(b"key"))
    created=service.save(**fields,secret="synthetic-fixture-only")
    sid=created["id"]
    assert "credential_ref" not in created
    restored=LocalSSHEnrollment(tmp_path)
    assert restored.owner_records()[0]["id"]==sid
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert b"synthetic-fixture-only" not in path.read_bytes()
    with pytest.raises(SSHAllowError, match="credential_reentry_required"):
        restored.save(**{**fields,"host":"other.example.org"},server_id=sid)
    changed=restored.save(**fields,server_id=sid,secret="replacement-fixture")
    assert changed["id"]==sid
    assert len(list((tmp_path/"vault").glob("*.dpapi")))==1
    restored.revoke(sid)
    with pytest.raises(SSHAllowError,match="server_not_authorized"):
        restored.store.resolve_enabled(sid)
    assert restored.remove(sid)["removed"]
    assert not list((tmp_path/"vault").glob("*.dpapi"))

@pytest.mark.skipif(sys.platform != "win32", reason="Windows DPAPI and writer lock")
def test_duplicate_rejected_before_writing_secret(tmp_path):
    service=LocalSSHEnrollment(tmp_path)
    fields=dict(name="Example",host="example.org",port=22,username="user",
                authentication="password",fingerprint=fingerprint_sha256(b"key"))
    service.save(**fields,secret="fixture")
    with pytest.raises(SSHAllowError,match="duplicate_server"):
        service.save(**fields,secret="fixture2")
    assert len(list((tmp_path/"vault").glob("*.dpapi")))==1
