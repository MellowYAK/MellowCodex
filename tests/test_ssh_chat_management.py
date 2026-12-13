import asyncio
import inspect
import pytest
from test_ssh_integration import server, run, PASSWORD
from hub.ssh_local import LocalSSHEnrollment
from hub.ssh_native import SSHRuntime

def test_chat_draft_management_and_probe(tmp_path, server):
    local=LocalSSHEnrollment(tmp_path/"ssh")
    draft=local.save(name="Fixture",host="127.0.0.1",port=server.port,username="password-user",
                     authentication="password",fingerprint=None,enabled=False,secret=PASSWORD)
    opened=[]
    runtime=SSHRuntime(enrollment=local,open_manager=lambda data:(opened.append(data) or {"requested":True}))
    try:
        listing=run(runtime,"ssh_servers_list")["servers"][0]
        assert listing["credential_saved"] is True and "credential_ref" not in listing
        probe=run(runtime,"ssh_server_probe",{"server_id":draft["id"]})
        assert probe["state"]=="host_key_observed" and not probe["authenticated"]
        assert not server.attempts
        assert not local.owner_records()[0]["enabled"]
        for action in ("change_password","change_key","enable","disable","revoke"):
            result=run(runtime,"ssh_server_edit",{"server_id":draft["id"],"action":action})
            assert result["state"]=="local_confirmation_required"
            assert opened[-1]["action"]==action
        assert run(runtime,"ssh_server_edit",{"server_id":draft["id"],"name":"Renamed"})["requested"]
        assert opened[-1]["name"]=="Renamed"
        assert local.owner_records()[0]["name"]=="Fixture"
        assert run(runtime,"ssh_server_edit",{"server_id":draft["id"],"password":"not-allowed"})["state"]=="failed"
        assert run(runtime,"ssh_connect",{"server_id":draft["id"]})["error"]=="server_not_authorized"
    finally:
        runtime._reaper_stop.set()
        runtime.manager.close_all()

def test_password_update_from_local_dialog(tmp_path,monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication,QDialog,QMessageBox
    from hub.ssh_ui import ServerEditor,SSHManagerDialog
    app=QApplication.instance() or QApplication([])
    local=LocalSSHEnrollment(tmp_path/"ssh")
    draft=local.save(name="Fixture",host="example.org",port=22,username="user",
                      authentication="password",fingerprint=None,enabled=False,secret="fixture-old")
    manager=SSHManagerDialog(None,"en",enrollment=local)
    captured=[]
    monkeypatch.setattr(manager,"edit",lambda **kw:captured.append(kw))
    manager.accept_request({"operation":"ssh_server_edit","server_id":draft["id"],"action":"change_password"})
    assert captured[0]["require_credential"] and captured[0]["method"]=="password"
    assert captured[0]["prefill"]=={"enabled":False}
    editor=ServerEditor(None,local,"en",**captured[0])
    warnings=[]
    monkeypatch.setattr(QMessageBox,"warning",lambda *args:warnings.append(args))
    editor._save()
    assert warnings and editor.result()!=QDialog.Accepted
    editor.password.setText("fixture-new")
    editor._save()
    assert editor.result()==QDialog.Accepted and not editor.password.text()
    stored=local.owner_records()[0]
    assert stored["credential_saved"] and not stored["enabled"]
    assert len(list((tmp_path/"ssh"/"vault").glob("*.dpapi")))==1
    manager.close()

def test_mcp_edit_contract():
    from hub.ssh_mcp import register
    class Gateway:
        def __init__(self):self.tools={}
        def tool(self,annotations=None):
            def decorate(fn):self.tools[fn.__name__]=fn;return fn
            return decorate
    gateway=Gateway()
    calls=[]
    async def direct(chat,req,instruction,tool,args):
        calls.append((tool,args));return {"requested":True}
    register(gateway,direct,None,None,None,lambda v:v,object(),object())
    edit=gateway.tools["ssh_server_edit"]
    assert "password" not in inspect.signature(edit).parameters
    asyncio.run(edit("chat","request","server",action="change_password"))
    assert calls[-1]==("ssh_server_edit",{"server_id":"server","action":"change_password"})
    asyncio.run(edit("chat","request2","server",name="New",port=2222,enabled=False))
    assert calls[-1][1]["enabled"] is False
    assert calls[-1][1]["port"]==2222
