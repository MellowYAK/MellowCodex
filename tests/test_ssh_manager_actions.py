import os
import time
import json
import pytest
from test_ssh_integration import server, add, run, PASSWORD
from hub.ssh_local import LocalSSHEnrollment
from hub.ssh_native import SSHRuntime

def test_manager_real_probe_and_authentication(tmp_path, server, monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication, QDialog
    from hub.ssh_ui import SSHManagerDialog, ServerEditor
    app=QApplication.instance() or QApplication([])
    local=LocalSSHEnrollment(tmp_path/"ssh")
    draft=local.save(name="Fixture",host="127.0.0.1",port=server.port,username="password-user",
                     authentication="password",fingerprint=None,enabled=False,secret=PASSWORD)
    runtime=SSHRuntime(enrollment=local)
    calls=[]
    def invoke(op,args,callback):
        calls.append(op)
        callback(run(runtime,op,args))
    manager=SSHManagerDialog(None,enrollment=local,language="en",run=invoke)
    editor=ServerEditor(manager,local,"en",record=draft)
    editor.show()
    editor._probe()
    deadline=time.monotonic()+10
    while not editor.probe.isEnabled() and time.monotonic()<deadline:
        app.processEvents()
        time.sleep(.01)
    assert editor.fingerprint.text().startswith("SHA256:")
    assert not editor.confirmed.isChecked()
    assert not server.attempts
    assert "Authentication: No" in editor.probe_status.text()
    editor.confirmed.setChecked(True)
    editor._save()
    assert editor.result()==QDialog.Accepted
    manager.refresh()
    manager.table.selectRow(0)
    try:
        manager.perform("ssh_test_connection")
        assert "Authentication: Yes" in manager.status.text()
        assert server.attempts and runtime.manager.connections("fixture-chat")==[]
        manager.perform("ssh_connect")
        assert manager.session_id
        assert "Connect: Yes" in manager.status.text()
        assert len(runtime.manager.connections("fixture-chat"))==1
        from PySide6.QtWidgets import QInputDialog
        monkeypatch.setattr(QInputDialog,"getItem",lambda *a,**k: (a[3][0],True))
        manager.disconnect()
        assert manager.session_id is None
        assert runtime.manager.connections("fixture-chat")==[]
        assert calls==["ssh_test_connection","ssh_connect","ssh_connections_list","ssh_disconnect"]
    finally:
        manager.close()
        runtime._reaper_stop.set()
        runtime.manager.close_all()

def test_manual_http_bridge_real_ssh_receipts(tmp_path, server, monkeypatch):
    import httpx
    from types import SimpleNamespace
    from hub import config, ssh_allow
    from hub.ssh_ui import ManualSSHBridge
    local=LocalSSHEnrollment(tmp_path/"ssh")
    record=add(local,server)
    runtime=SSHRuntime(enrollment=local)
    state=tmp_path/"state";state.mkdir()
    (state/"hub.key").write_text("fixture-local-api-key")
    monkeypatch.setattr(config,"STATE",state)
    monkeypatch.setattr(ssh_allow,"default_ssh_root",lambda:tmp_path/"ssh")
    tasks={}
    reviewed=[]
    def respond(request):
        path=request.url.path
        body=json.loads(request.content) if request.content else {}
        if path=="/api/projects": return httpx.Response(200,json={"id":"fixture-project"})
        if path=="/api/chats":return httpx.Response(200,json={"id":"fixture-chat"})
        if path.endswith("/direct-action"):
            op=body["tool"];args=body["arguments"]
            result=run(runtime,op,args)
            tid=str(len(tasks)+1)
            tasks[tid]={"id":tid,"state":"waiting_review","revision":5,"result":json.dumps({"execution_succeeded":True,"actions":[{"tool":op,"args":args,"state":"complete","result":result}]})}
            return httpx.Response(200,json={"id":tid,"state":"queued"})
        if path.endswith("/review"):
            tid=path.split("/")[-2]
            assert body["decision"]=="approve"
            reviewed.append(tid)
            return httpx.Response(200,json={"id":tid,"state":"done"})
        return httpx.Response(200,json=tasks[path.split("/")[-1]])
    original=httpx.Client
    monkeypatch.setattr(httpx,"Client",lambda **kwargs:original(transport=httpx.MockTransport(respond),**kwargs))
    bridge=SimpleNamespace(chat_id=None)
    try:
        test=ManualSSHBridge._execute(bridge,"ssh_test_connection",{"server_id":record["id"]})
        assert test["authenticated"] is True
        connection=ManualSSHBridge._execute(bridge,"ssh_connect",{"server_id":record["id"]})
        assert connection["state"]=="connected"
        assert len(ManualSSHBridge._execute(bridge,"ssh_connections_list",{})["connections"])==1
        assert ManualSSHBridge._execute(bridge,"ssh_disconnect",{"session_id":connection["session_id"]})["state"]=="disconnected"
        assert len(reviewed)==4 and len(server.attempts)==2
    finally:
        runtime._reaper_stop.set()
        runtime.manager.close_all()
