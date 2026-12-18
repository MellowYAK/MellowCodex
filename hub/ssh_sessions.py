"""SSH sessions for the existing task runner, not a separate task queue.

Runtime entry points require real task context and verified native runner admission.
Local files must be opened by the existing filesystem authorization path.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import threading
import time
import queue
from uuid import uuid4
from .ssh_allow import SSHAllowError, SSHAllowStore
from .ssh_transport import ConnectionContext, SSHConnectionError, connect_verified, _default_authorize, _target


class _Interrupted(SSHConnectionError):
    pass

def _bounded_request(call, close, deadline, cancelled):
    result=queue.Queue(maxsize=1)
    def worker():
        try:result.put((True,call()))
        except Exception as exc:result.put((False,exc))
    threading.Thread(target=worker,daemon=True,name="ssh-protocol-request").start()
    while True:
        status="cancelled" if cancelled() else "timed_out" if time.monotonic()>=deadline else None
        if status:
            try:close()
            except Exception:pass
            raise _Interrupted(status)
        try:ok,value=result.get(timeout=.05)
        except queue.Empty:continue
        if ok:return value
        raise value

def _identity(s):
    return (s.id, s.host, s.port, s.username, s.authentication, s.credential_ref,
            s.fingerprint, s.enabled, s.added_at)


@dataclass
class _Session:
    id: str
    chat_id: str
    server: object
    transport: object
    lock: object = field(default_factory=threading.RLock)

    def public(self):
        return {"session_id": self.id, "server_id": self.server.id,
                "host": self.server.host, "port": self.server.port,
                "username": self.server.username, "state": "connected"}


class SSHSessionManager:
    def __init__(self, store, authenticate_local, sanitize_output, *,
                 authorize=_default_authorize, connect=connect_verified):
        if not callable(authenticate_local) or not callable(sanitize_output):
            raise SSHConnectionError("protected_credential_boundary_required")
        self._store, self._authenticate, self._sanitize = store, authenticate_local, sanitize_output
        self._authorize, self._connect = authorize, connect
        self._sessions = {}
        self._lock = threading.RLock()

    def _remove(self, session):
        with self._lock:
            self._sessions.pop(session.id, None)
        try:
            session.transport.close()
        except Exception:
            pass

    def _current(self, session):
        try:
            current = self._store.resolve_enabled(session.server.id)
            if (_identity(current) != _identity(session.server)
                    or not session.transport.is_active()
                    or not session.transport.is_authenticated()):
                raise SSHConnectionError("session_invalidated")
            return current
        except Exception:
            self._remove(session)
            raise SSHConnectionError("session_invalidated") from None

    def _get(self, session_id, context):
        if not isinstance(context, ConnectionContext):
            raise SSHConnectionError("task_context_required")
        with self._lock:
            session = self._sessions.get(session_id)
        if session is None or session.chat_id != context.chat_id:
            raise SSHConnectionError("session_not_found")
        self._current(session)
        return session

    def _permit(self, session, context, operation, args, *, action="execute.destructive"):
        current = self._current(session)
        try:
            decision = self._authorize(
                chat_id=context.chat_id, task_id=context.task_id,
                task_revision=context.task_revision, action_id=context.action_id,
                authority="runtime", action=action, target=_target(current),
                arguments={"operation": operation, "session_id": session.id,
                           "server_id": current.id, "fingerprint": current.fingerprint, **args},
                risk=("DESTRUCTIVE_ACTION" if action == "execute.destructive" else "REVERSIBLE_ACTION"),
                scope="ssh")
            if not decision.allowed or not decision.admission_verified:
                raise SSHConnectionError("native_task_admission_required")
        except SSHConnectionError:
            raise
        except Exception:
            raise SSHConnectionError("native_task_admission_unavailable") from None
        self._current(session)

    def connect(self, server_id, context, *, timeout=15):
        if not isinstance(context, ConnectionContext):
            raise SSHConnectionError("task_context_required")
        original = self._store.resolve_enabled(server_id)
        transport = self._connect(self._store, server_id, context, self._authenticate,
                                  timeout=timeout, authorize=self._authorize)
        try:
            current = self._store.resolve_enabled(server_id)
            if _identity(current) != _identity(original):
                raise SSHConnectionError("server_authorization_changed")
            session = _Session(uuid4().hex, context.chat_id, current, transport)
            with self._lock:
                self._sessions[session.id] = session
            return session.public()
        except Exception:
            try:
                transport.close()
            except Exception:
                pass
            raise SSHConnectionError("server_authorization_changed") from None

    def connections(self, chat_id):
        with self._lock:
            sessions = [s for s in self._sessions.values() if s.chat_id == chat_id]
        result = []
        for session in sessions:
            try:
                self._current(session)
                result.append(session.public())
            except SSHConnectionError:
                pass
        return result

    def disconnect(self, session_id, context):
        session = self._get(session_id, context)
        with session.lock:
            self._permit(session, context, "ssh_disconnect", {}, action="stop")
            self._remove(session)
        return {"session_id": session_id, "state": "disconnected"}

    def revoke_local(self, server_id):
        """Owner-side revocation cleanup, not an MCP method."""
        with self._lock:
            sessions = [s for s in self._sessions.values() if s.server.id == server_id]
        for session in sessions:
            self._remove(session)

    def reap_invalid(self):
        with self._lock:
            sessions=list(self._sessions.values())
        for session in sessions:
            try:self._current(session)
            except SSHConnectionError:pass

    def close_all(self):
        with self._lock:
            sessions = list(self._sessions.values())
        for session in sessions:
            self._remove(session)

    def execute(self, session_id, context, command, *, timeout=60,
                cancelled=lambda: False, output_limit=262144):
        if not isinstance(command, str) or not command.strip() or len(command) > 32768 or "\x00" in command:
            raise SSHConnectionError("invalid_command")
        if type(timeout) not in (int, float) or not 0 < timeout <= 3600:
            raise SSHConnectionError("invalid_timeout")
        if type(output_limit) is not int or not 1024 <= output_limit <= 1048576:
            raise SSHConnectionError("invalid_output_limit")
        session = self._get(session_id, context)
        deadline = time.monotonic() + timeout
        out, err = bytearray(), bytearray()
        truncated = False
        status, exit_code, channel = "failed", None, None
        with session.lock:
            # Arbitrary remote shell is always effectful; never downgrade using a
            # Windows command classifier or caller-provided read-only flag.
            self._permit(session, context, "ssh_execute", {"command": command, "timeout": timeout})
            try:
                if cancelled():
                    return {"task_id": context.task_id, "state": "cancelled", "exit_code": None,
                            "stdout": "", "stderr": "", "remote_completion_unknown": False, "truncated": False}
                channel = _bounded_request(lambda:session.transport.open_session(timeout=min(timeout,15)),
                    session.transport.close,deadline,cancelled)
                channel.settimeout(min(timeout,15))
                _bounded_request(lambda:channel.exec_command(command),channel.close,deadline,cancelled)
                while True:
                    if cancelled():
                        status = "cancelled"
                        break
                    if time.monotonic() >= deadline:
                        status = "timed_out"
                        break
                    self._current(session)
                    progress = False
                    for ready, receive, target in ((channel.recv_ready, channel.recv, out),
                                                   (channel.recv_stderr_ready, channel.recv_stderr, err)):
                        if ready():
                            data = receive(32768)
                            room = max(0, output_limit - len(out) - len(err))
                            target.extend(data[:room])
                            truncated = truncated or len(data) > room
                            progress = progress or bool(data)
                    if channel.exit_status_ready() and not channel.recv_ready() and not channel.recv_stderr_ready():
                        code = channel.recv_exit_status()
                        exit_code = code if code >= 0 else None
                        status = "completed" if exit_code is not None else "unknown"
                        break
                    if not progress:
                        time.sleep(0.02)
            except _Interrupted as exc:
                status=str(exc)
            except Exception:
                status = "unknown" if channel is not None else "failed"
            finally:
                if channel is not None:
                    try:
                        channel.close()
                    except Exception:

                        pass
            try:
                # A truncated secret may straddle the retained output boundary.
                # Fail closed rather than return an incomplete credential fragment.
                stdout = "" if truncated else self._sanitize(session.server,bytes(out))
                stderr = "" if truncated else self._sanitize(session.server,bytes(err))
                if not isinstance(stdout, str) or not isinstance(stderr, str):
                    raise ValueError()
            except Exception:
                stdout = stderr = ""
                status = "output_redaction_failed"
        return {"task_id": context.task_id, "state": status, "exit_code": exit_code,
                "stdout": stdout, "stderr": stderr, "truncated": truncated,
                "remote_completion_unknown": status != "completed" and channel is not None}

    def transfer(self, session_id, context, *, direction, local_file, local_scope,
                 remote_path, timeout=60, cancelled=lambda: False):
        if direction not in ("upload", "download"):
            raise SSHConnectionError("invalid_transfer_direction")
        if not isinstance(remote_path, str) or not remote_path or "\x00" in remote_path or len(remote_path) > 4096:
            raise SSHConnectionError("invalid_remote_path")
        if not isinstance(local_scope, str) or not local_scope:
            raise SSHConnectionError("local_filesystem_guard_required")
        if type(timeout) not in (int, float) or not 0 < timeout <= 3600:
            raise SSHConnectionError("invalid_timeout")
        session = self._get(session_id, context)
        deadline = time.monotonic() + timeout
        transferred, state, sftp = 0, "failed", None
        with session.lock:
            self._permit(session, context, "ssh_" + direction,
                         {"local_scope": local_scope, "remote_path": remote_path, "timeout": timeout})
            class TransferStopped(Exception):
                pass
            def progress(count, total):
                nonlocal transferred, state
                transferred = count
                if cancelled():
                    state = "cancelled"
                    raise TransferStopped()
                if time.monotonic() >= deadline:
                    state = "timed_out"
                    raise TransferStopped()
                self._current(session)
            try:
                if cancelled():
                    return {"task_id": context.task_id, "state": "cancelled",
                            "bytes_transferred": 0, "partial_possible": False}
                sftp = _bounded_request(session.transport.open_sftp_client,
                    session.transport.close,deadline,cancelled)
                sftp.get_channel().settimeout(min(timeout, 15))
                if direction == "upload":
                    sftp.putfo(local_file, remote_path, callback=progress, confirm=True)
                else:
                    sftp.getfo(remote_path, local_file, callback=progress)
                state = "completed"
            except _Interrupted as exc:
                state=str(exc)
            except TransferStopped:
                pass
            except Exception:
                state = "failed"
            finally:
                if sftp is not None:
                    try:
                        sftp.close()
                    except Exception:
                        pass
        return {"task_id": context.task_id, "state": state,
                "bytes_transferred": transferred,
                "partial_possible": sftp is not None and state != "completed"}
