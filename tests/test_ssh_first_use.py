import time
import pytest
from test_ssh_integration import server, run, PASSWORD
from hub.ssh_local import LocalSSHEnrollment
from hub.ssh_native import SSHRuntime

@pytest.mark.parametrize("accept", [False, True])
def test_automatic_key_and_local_consent(tmp_path, server, monkeypatch, accept):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
    from hub.ssh_ui import ServerEditor
    app=QApplication.instance() or QApplication([])
    local=LocalSSHEnrollment(tmp_path/"ssh")
    draft=local.save(name="Fixture",host="127.0.0.1",port=server.port,username="password-user",
                     authentication="password",fingerprint=None,enabled=False,secret=PASSWORD)
    prompts=[]
    def consent(*args):
        assert not server.attempts
        prompts.append(args[2])
        return QMessageBox.Yes if accept else QMessageBox.No
    monkeypatch.setattr(QMessageBox,"question",consent)
    editor=ServerEditor(None,local,"en",record=draft)
    editor.show()
    assert editor.enabled.isChecked() and not editor.fingerprint.text()
    editor._save()
    deadline=time.monotonic()+15
    while not prompts and time.monotonic()<deadline:
        app.processEvents()
        time.sleep(.01)
    assert len(prompts)==1 and "SHA256:" in prompts[0]
    stored=local.owner_records()[0]
    assert stored["enabled"] is accept
    assert bool(stored["fingerprint"]) is accept
    assert not server.attempts
    if accept:
        assert editor.result()==QDialog.Accepted
        runtime=SSHRuntime(enrollment=local)
        try:
            assert run(runtime,"ssh_test_connection",{"server_id":draft["id"]})["authenticated"] is True
            assert len(server.attempts)==1
        finally:
            runtime._reaper_stop.set()
            runtime.manager.close_all()
    else:
        assert editor.isVisible()
        editor.reject()

def test_manual_expected_pin_mismatch_blocks_first_use(tmp_path, server, monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication, QMessageBox
    from hub.ssh_allow import fingerprint_sha256
    from hub.ssh_ui import ServerEditor
    app=QApplication.instance() or QApplication([])
    local=LocalSSHEnrollment(tmp_path/"ssh")
    draft=local.save(name="Fixture",host="127.0.0.1",port=server.port,username="password-user",
                     authentication="password",fingerprint=None,enabled=False,secret=PASSWORD)
    monkeypatch.setattr(QMessageBox,"question",lambda *a:pytest.fail("Mismatch must never prompt for trust"))
    editor=ServerEditor(None,local,"en",record=draft)
    wrong=fingerprint_sha256(b"wrong")
    editor.fingerprint.setText(wrong)
    editor.show()
    editor._save()
    deadline=time.monotonic()+15
    while not editor.probe.isEnabled() and time.monotonic()<deadline:
        app.processEvents()
        time.sleep(.01)
    assert "differs" in editor.probe_status.text()
    assert editor.fingerprint.text()==wrong
    assert not local.owner_records()[0]["enabled"] and not server.attempts
    editor.reject()

def test_catalog_keys():
    from hub.i18n import t
    for lang in ("en","he","ru"):
        assert t("ssh.first_use_question",lang,host="example.org",port=22,fingerprint="SHA256:fixture")
