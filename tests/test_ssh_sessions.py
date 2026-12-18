import io
from types import SimpleNamespace
import pytest
from hub.ssh_allow import SSHAllowStore, SSHServer, fingerprint_sha256, utc_now
from hub.ssh_transport import ConnectionContext, SSHConnectionError
from hub.ssh_sessions import SSHSessionManager

class Channel:
    def __init__(self): self.out=[b"ok"]; self.err=[b"warning"]; self.closed=False
    def settimeout(self, timeout): pass
    def exec_command(self, command): self.command=command
    def recv_ready(self): return bool(self.out)
    def recv_stderr_ready(self): return bool(self.err)
    def recv(self, size): return self.out.pop(0)
    def recv_stderr(self, size): return self.err.pop(0)
    def exit_status_ready(self): return not self.out and not self.err
    def recv_exit_status(self): return 0
    def close(self): self.closed=True

class SFTP:
    def get_channel(self): return SimpleNamespace(settimeout=lambda value: None)
    def putfo(self, file, path, callback, confirm): callback(len(file.read()), 3)
    def getfo(self, path, file, callback):
        file.write(b"abc"); callback(3,3)
    def close(self): pass

class Transport:
    def __init__(self): self.closed=False; self.channel=None
    def close(self): self.closed=True
    def is_active(self): return not self.closed
    def is_authenticated(self): return not self.closed
    def open_session(self, timeout):
        self.channel=Channel(); return self.channel
    def open_sftp_client(self): return SFTP()

def context(chat="chat", task="task"):
    return ConnectionContext(chat, task, 1, "action-"+task)

@pytest.fixture
def setup(tmp_path):
    store=SSHAllowStore(tmp_path)
    for n in ("a","b"):
        store.owner_save(SSHServer(n,n,n+".example.org","user","key",n*32,utc_now(),
                                  fingerprint=fingerprint_sha256(n.encode()),enabled=True))
    calls=[]; transports=[]
    def auth(**kw):
        calls.append(kw)
        return SimpleNamespace(allowed=True, admission_verified=True)
    def connect(*args, **kw):
        transport=Transport(); transports.append(transport); return transport
    manager=SSHSessionManager(store,lambda *a:None,lambda s,b:b.decode(),authorize=auth,connect=connect)
    return manager,store,calls,transports

def test_connections_are_chat_scoped_and_revoked(setup):
    manager,store,calls,transports=setup
    a=manager.connect("a",context())
    manager.connect("b",context())
    assert len(manager.connections("chat"))==2
    assert manager.connections("other")==[]
    with pytest.raises(SSHConnectionError, match="session_not_found"):
        manager.execute(a["session_id"],context("other"),"uname")
    store.owner_revoke("a")
    assert len(manager.connections("chat"))==1
    assert transports[0].closed
    manager.close_all()

def test_command_uses_exact_effectful_owner_authorization(setup):
    manager,store,calls,transports=setup
    sid=manager.connect("a",context())["session_id"]
    result=manager.execute(sid,context(task="run"),"uname")
    assert result["state"]=="completed" and result["exit_code"]==0
    assert result["stdout"]=="ok" and result["stderr"]=="warning"
    assert calls[-1]["action"]=="execute.destructive"
    assert calls[-1]["arguments"]["command"]=="uname"
    assert calls[-1]["task_id"]=="run"
    assert transports[0].channel.closed

def test_cancel_before_dispatch(setup):
    manager,store,calls,transports=setup
    sid=manager.connect("a",context())["session_id"]
    result=manager.execute(sid,context(),"uname",cancelled=lambda:True)
    assert result["state"]=="cancelled" and not result["remote_completion_unknown"]
    assert transports[0].channel is None

def test_transfer_and_disconnect(setup):
    manager,store,calls,transports=setup
    sid=manager.connect("a",context())["session_id"]
    up=manager.transfer(sid,context(),direction="upload",local_file=io.BytesIO(b"abc"),
                        local_scope="fixture-authorized-file",remote_path="/tmp/fixture")
    assert up["state"]=="completed" and up["bytes_transferred"]==3
    target=io.BytesIO()
    down=manager.transfer(sid,context(),direction="download",local_file=target,
                          local_scope="fixture-authorized-file",remote_path="/tmp/fixture")
    assert down["state"]=="completed" and target.getvalue()==b"abc"
    assert manager.disconnect(sid,context())["state"]=="disconnected"
    assert transports[0].closed
