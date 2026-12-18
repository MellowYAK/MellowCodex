"""Real loopback SSH protocol acceptance using synthetic local credentials."""
import io, os, socket, threading, time
from pathlib import Path
import pytest
import paramiko

from hub.ssh_allow import fingerprint_sha256
from hub.ssh_local import LocalSSHEnrollment, probe_host_key
from hub.ssh_native import SSHRuntime, SSH_NAMES
from hub.ssh_transport import ConnectionContext

PASSWORD="fixture-ssh-password-not-real"

class FixtureSFTP(paramiko.SFTPServerInterface):
    def __init__(self, server, *args, root=None, **kwargs):
        super().__init__(server,*args,**kwargs)
        self.root=Path(root).resolve()
    def _path(self,path):
        p=(self.root/path.lstrip("/")).resolve()
        if not p.is_relative_to(self.root):raise OSError("outside fixture")
        return p
    def stat(self,path):
        try:return paramiko.SFTPAttributes.from_stat(self._path(path).stat())
        except OSError as e:return paramiko.SFTPServer.convert_errno(e.errno or 13)
    lstat=stat
    def open(self,path,flags,attr):
        try:
            fd=os.open(self._path(path),flags|getattr(os,"O_BINARY",0),0o600)
            mode="r+b" if flags & os.O_RDWR else "wb" if flags & os.O_WRONLY else "rb"
            file=os.fdopen(fd,mode)
            handle=paramiko.SFTPHandle(flags)
            handle.readfile=handle.writefile=file
            return handle
        except OSError as e:return paramiko.SFTPServer.convert_errno(e.errno or 13)

class FixtureAuth(paramiko.ServerInterface):
    def __init__(self, fixture):self.fixture=fixture
    def get_allowed_auths(self,username):return "password,publickey"
    def check_auth_password(self,username,password):
        self.fixture.attempts.append(("password",username))
        return paramiko.AUTH_SUCCESSFUL if username=="password-user" and password==PASSWORD else paramiko.AUTH_FAILED
    def check_auth_publickey(self,username,key):
        self.fixture.attempts.append(("key",username))
        return paramiko.AUTH_SUCCESSFUL if username=="key-user" and key==self.fixture.user_key else paramiko.AUTH_FAILED
    def check_channel_request(self,kind,chanid):
        return paramiko.OPEN_SUCCEEDED if kind=="session" else paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED
    def check_channel_exec_request(self,channel,command):
        if command!=b"fixture-command":return False
        def output():
            try:
                channel.sendall(("fixture output "+PASSWORD+"\n").encode())
                channel.send_stderr(b"fixture stderr\n")
                channel.send_exit_status(0)
                channel.shutdown_write()
            except Exception:pass
        threading.Thread(target=output,daemon=True).start()
        return True

class FixtureServer:
    def __init__(self,root):
        self.root=root
        self.host_key=paramiko.RSAKey.generate(2048)
        self.user_key=paramiko.RSAKey.generate(2048)
        self.attempts=[]
        self.transports=[]
        self.stop=threading.Event()
        self.sock=socket.socket()
        self.sock.bind(("127.0.0.1",0))
        self.sock.listen(10);self.sock.settimeout(.2)
        self.port=self.sock.getsockname()[1]
        self.thread=threading.Thread(target=self._listen,daemon=True);self.thread.start()
    def _listen(self):
        while not self.stop.is_set():
            try:conn,_=self.sock.accept()
            except socket.timeout:continue
            except OSError:break
            threading.Thread(target=self._serve,args=(conn,),daemon=True).start()
    def _serve(self,conn):
        transport=paramiko.Transport(conn);self.transports.append(transport)
        transport.add_server_key(self.host_key)
        transport.set_subsystem_handler("sftp",paramiko.SFTPServer,FixtureSFTP,root=self.root)
        try:
            transport.start_server(server=FixtureAuth(self))
            channels=[]
            while transport.is_active() and not self.stop.is_set():
                channel=transport.accept(.2)
                if channel is not None:channels.append(channel)
        except Exception:pass
        finally:transport.close()
    def close(self):
        self.stop.set();self.sock.close()
        for t in self.transports:t.close()
        self.thread.join(2)

@pytest.fixture
def server(tmp_path):
    root=tmp_path/"remote";root.mkdir()
    fixture=FixtureServer(root)
    yield fixture
    fixture.close()

def context(chat="fixture-chat"):
    from uuid import uuid4
    return ConnectionContext(chat,uuid4().hex,1,uuid4().hex)

def run(runtime,operation,args=None,chat="fixture-chat",workspace=None):
    return runtime.run_after_native_gate(context(chat),operation,args or {},
        workspace=workspace,resolve_path=(lambda p: Path(workspace)/p) if workspace else None)

def add(local,server,username="password-user",secret=PASSWORD,method="password",fingerprint=None):
    return local.save(name=username,host="127.0.0.1",port=server.port,username=username,
        authentication=method,fingerprint=fingerprint or fingerprint_sha256(server.host_key.asbytes()),secret=secret)

def test_actual_password_key_sftp_and_revocation(tmp_path,server):
    local=LocalSSHEnrollment(tmp_path/"vault-home")
    probe=probe_host_key("127.0.0.1",server.port)
    assert probe["fingerprint"]==fingerprint_sha256(server.host_key.asbytes())
    a=local.save(name="Password fixture",host="127.0.0.1",port=server.port,username="password-user",
                 authentication="password",fingerprint=probe["fingerprint"],secret=PASSWORD,
                 public_host_key=probe)
    pem=io.StringIO();server.user_key.write_private_key(pem)
    b=add(local,server,username="key-user",secret=pem.getvalue(),method="key")
    runtime=SSHRuntime(enrollment=local)
    try:
        assert run(runtime,"ssh_test_connection",{"server_id":a["id"]})["authenticated"]
        first=run(runtime,"ssh_connect",{"server_id":a["id"]})
        assert first.get("state")=="connected",first
        second=run(runtime,"ssh_connect",{"server_id":b["id"]})
        assert second.get("state")=="connected",second
        sid=first["session_id"]
        assert len(run(runtime,"ssh_connections_list")["connections"])==2
        assert run(runtime,"ssh_connections_list",chat="other")["connections"]==[]
        result=run(runtime,"ssh_execute",{"session_id":sid,"command":"fixture-command"})
        assert result["state"]=="completed" and result["exit_code"]==0,result
        assert "fixture output" in result["stdout"] and PASSWORD not in result["stdout"]
        assert "[REDACTED]" in result["stdout"]
        workspace=tmp_path/"workspace";workspace.mkdir()
        (workspace/"upload.txt").write_bytes(b"actual SSH SFTP fixture")
        upload=run(runtime,"ssh_upload",{"session_id":sid,"path":"upload.txt","remote_path":"/uploaded.txt"},workspace=workspace)
        assert upload["state"]=="completed",upload
        assert (server.root/"uploaded.txt").read_bytes()==b"actual SSH SFTP fixture"
        download=run(runtime,"ssh_download",{"session_id":sid,"path":"download.txt","remote_path":"/uploaded.txt"},workspace=workspace)
        assert download["state"]=="completed",download
        assert (workspace/"download.txt").read_bytes()==(workspace/"upload.txt").read_bytes()
        assert run(runtime,"ssh_disconnect",{"session_id":sid})["state"]=="disconnected"
        again=run(runtime,"ssh_connect",{"server_id":a["id"]})
        assert again["state"]=="connected"
        local.revoke(a["id"]);runtime.manager.reap_invalid()
        assert all(s["server_id"]!=a["id"] for s in run(runtime,"ssh_connections_list")["connections"])
        assert run(runtime,"ssh_connect",{"server_id":a["id"]})["error"]=="server_not_authorized"
        assert run(runtime,"ssh_disconnect",{"session_id":second["session_id"]})["state"]=="disconnected"
        assert LocalSSHEnrollment(tmp_path/"vault-home").owner_records()
        assert (tmp_path/"vault-home"/"known_hosts").read_text()
        for p in (tmp_path/"vault-home").rglob("*"):
            if p.is_file():assert PASSWORD.encode() not in p.read_bytes()
    finally:
        runtime._reaper_stop.set();runtime.manager.close_all()

def test_real_unauthorized_wrong_password_and_changed_key(tmp_path,server):
    local=LocalSSHEnrollment(tmp_path/"wrong")
    bad=add(local,server,secret="wrong-fixture")
    runtime=SSHRuntime(enrollment=local)
    try:
        assert run(runtime,"ssh_connect",{"server_id":"unknown"})["error"]=="server_not_authorized"
        assert not server.attempts
        result=run(runtime,"ssh_connect",{"server_id":bad["id"]})
        assert result["state"]=="failed" and "authentication" in result["error"],result
        assert server.attempts
    finally:runtime._reaper_stop.set();runtime.manager.close_all()
    separate=LocalSSHEnrollment(tmp_path/"mismatch")
    entry=add(separate,server,fingerprint=fingerprint_sha256(b"not-the-host-key"))
    runtime=SSHRuntime(enrollment=separate)
    before=len(server.attempts)
    try:
        result=run(runtime,"ssh_connect",{"server_id":entry["id"]})
        assert result["error"]=="host_key_changed",result
        assert len(server.attempts)==before
    finally:runtime._reaper_stop.set();runtime.manager.close_all()

def test_named_mcp_registration_and_metadata_only(tmp_path):
    import inspect,asyncio
    from hub.ssh_mcp import register
    from hub.development.commands import DIRECT_NATIVE_TOOLS
    from hub.tools import CATALOG
    from hub.owner_policy_adapter import classify
    from hub.owner_policy import Risk
    class Gateway:
        def __init__(self):self.tools={}
        def tool(self,annotations=None):
            def decorate(fn):self.tools[fn.__name__]=fn;return fn
            return decorate
    gateway=Gateway()
    calls=[]
    async def direct(chat,req,instruction,tool,args):
        calls.append((chat,req,tool,args));return {"requested":True}
    async def task(tid):return {"id":tid,"goal":"SSH: ssh_execute","revision":3}
    async def cancel(*args):return {"state":"cancelled"}
    async def local(path):return {"turns":[{"id":"fixture-task"}]}
    register(gateway,direct,task,cancel,local,lambda v:v,object(),object())
    assert set(gateway.tools)==SSH_NAMES|{"ssh_execute_status","ssh_cancel"}
    assert SSH_NAMES<=DIRECT_NATIVE_TOOLS
    assert SSH_NAMES<={x["function"]["name"] for x in CATALOG}
    assert classify("ssh_execute",{})[0]==Risk.DESTRUCTIVE
    assert "password" not in inspect.signature(gateway.tools["ssh_server_add"]).parameters
    asyncio.run(gateway.tools["ssh_server_add"]("chat","request","localhost","user"))
    assert calls[-1][3]=={"host":"localhost","username":"user","port":22}
    assert asyncio.run(gateway.tools["ssh_execute_status"]("chat","fixture-task"))["id"]=="fixture-task"
    assert asyncio.run(gateway.tools["ssh_execute_status"]("chat","other"))["error"]=="ssh_task_not_found"
    assert asyncio.run(gateway.tools["ssh_cancel"]("chat","fixture-task",3))["state"]=="cancelled"

def test_native_ui_local_add_and_all_locale_keys(tmp_path,monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication,QDialog
    from hub.ssh_ui import ServerEditor,SSHManagerDialog
    from hub.i18n import catalog
    app=QApplication.instance() or QApplication([])
    local=LocalSSHEnrollment(tmp_path/"ssh")
    for lang in ("en","he","ru"):
        keys={k for k in catalog(lang) if k.startswith("ssh.")}
        assert len(keys)>=44
    dialog=SSHManagerDialog(None,enrollment=local,language="en")
    editor=ServerEditor(dialog,local,"en",prefill={"host":"example.org","username":"user","name":"Example"})
    editor.password.setText("fixture-ui-secret")
    editor.fingerprint.setText(fingerprint_sha256(b"fixture-host"))
    editor.confirmed.setChecked(True)
    editor._save()
    assert editor.result()==QDialog.Accepted
    dialog.refresh()
    assert dialog.table.rowCount()==1
    assert editor.password.text()==""
    dialog.close()
