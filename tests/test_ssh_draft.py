import os
import sys
import pytest
from hub.ssh_allow import SSHAllowError, fingerprint_sha256
from hub.ssh_local import LocalSSHEnrollment

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="Windows DPAPI")

def test_draft_then_first_pin(tmp_path):
    service = LocalSSHEnrollment(tmp_path)
    fields = dict(name="Example", host="example.org", port=22, username="user", authentication="password")
    draft = service.save(**fields, fingerprint=None, enabled=False, secret="synthetic-draft-secret")
    sid = draft["id"]
    with pytest.raises(SSHAllowError, match="server_not_authorized"):
        service.store.resolve_enabled(sid)
    with pytest.raises(SSHAllowError, match="host_key_unapproved"):
        service.save(**fields, fingerprint=None, enabled=True, server_id=sid)
    pin = fingerprint_sha256(b"fixture-key")
    approved = service.save(**fields, fingerprint=pin, enabled=True, server_id=sid)
    assert approved["id"] == sid
    assert service.store.resolve_enabled(sid).fingerprint == pin
    assert len(list((tmp_path/"vault").glob("*.dpapi"))) == 1
    with pytest.raises(SSHAllowError, match="credential_reentry_required"):
        service.save(**fields, fingerprint=fingerprint_sha256(b"changed"), server_id=sid)
    other = service.save(**{**fields, "username":"other"}, fingerprint=None, enabled=False, secret="fixture-other")
    with pytest.raises(SSHAllowError, match="conflicting_host_fingerprint"):
        service.save(**{**fields, "username":"other"}, fingerprint=fingerprint_sha256(b"changed"), server_id=other["id"])

@pytest.mark.parametrize("probe_read", [False, True])
def test_editor_saves_without_confirmation(tmp_path, monkeypatch, probe_read):
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
    from hub.ssh_ui import ServerEditor, SSHManagerDialog
    app = QApplication.instance() or QApplication([])
    service = LocalSSHEnrollment(tmp_path)
    manager = SSHManagerDialog(None, "en", enrollment=service)
    def unexpected(*args):
        pytest.fail("Unexpected modal warning")
    monkeypatch.setattr(QMessageBox, "warning", unexpected)
    editor = ServerEditor(manager, service, "en", prefill={"host":"example.org","username":"user"})
    editor.password.setText("synthetic-ui-secret")
    pin = fingerprint_sha256(b"fixture-key")
    if probe_read:
        editor.fingerprint.setText(pin)
    editor._save()
    assert editor.result() == QDialog.Accepted
    assert editor.password.text() == ""
    draft = service.owner_records()[0]
    assert draft["fingerprint"] is None and not draft["enabled"]
    manager.refresh()
    assert manager.table.item(0, 5).text() == "No"
    edit = ServerEditor(manager, service, "en", record=draft)
    edit.fingerprint.setText(pin)
    edit.confirmed.setChecked(True)
    edit._save()
    assert edit.result() == QDialog.Accepted
    assert service.store.resolve_enabled(draft["id"]).fingerprint == pin
    manager.close()
