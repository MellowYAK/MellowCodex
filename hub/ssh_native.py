"""SSH native task adapter. It is entered only after ToolRunner's existing gate.

No new broker, separate task queue, agent inference or secret-bearing MCP
arguments. The desktop enrollment flow writes the same local metadata and
DPAPI vault. The caller supplies the existing authenticated task identity.
"""
from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass
from pathlib import Path
import json
import threading
import re
import atexit

from .ssh_allow import SSHAllowError, normalize_host, utc_now
from .ssh_local import LocalSSHEnrollment
from .ssh_sessions import SSHSessionManager
from .ssh_transport import ConnectionContext, SSHConnectionError

STR = {"type": "string"}
INT = {"type": "integer"}
BOOL = {"type": "boolean"}
EDIT_ACTIONS = ("edit", "change_password", "change_key", "enable", "disable", "revoke")
EDIT_FIELDS = frozenset(("name", "host", "username", "port", "enabled", "authentication"))
SSH_SPECS = {
    "ssh_servers_list": ("List saved SSH servers, including disabled drafts and whether an encrypted credential is present. No secrets. Resolve a name or host to its exact ID before selecting a server.", {}, ()),
    "ssh_manager_open": ("Open the local SSH Manager; no credential input through MCP.", {}, ()),
    "ssh_server_add": ("Open a locally confirmed add-server dialog; user enters credentials locally.",
                       {"host": STR, "username": STR, "port": INT, "name": STR}, ("host", "username")),
    "ssh_server_edit": ("Manage a saved SSH server by ID, including disabled drafts. Prefill non-secret metadata or request local password/key replacement, enable, disable or revoke. Local owner confirms; never pass a secret.",
        {"server_id": STR, "action": {"type": "string", "enum": list(EDIT_ACTIONS)}, "name": STR, "host": STR,
         "username": STR, "port": INT, "enabled": BOOL, "authentication": {"type": "string", "enum": ["password", "key"]}}, ("server_id",)),
    "ssh_server_probe": ("Read the observed host key of a saved server without authentication or granting trust. Works on disabled drafts.", {"server_id": STR}, ("server_id",)),
    "ssh_server_remove": ("Open the locally confirmed remove-server dialog.", {"server_id": STR}, ("server_id",)),
    "ssh_test_connection": ("Test a locally approved SSH account and close the test session.", {"server_id": STR}, ("server_id",)),
    "ssh_connect": ("Connect an approved server; use the returned chat-scoped session ID.", {"server_id": STR}, ("server_id",)),
    "ssh_disconnect": ("Disconnect a chat-owned SSH session.", {"session_id": STR}, ("session_id",)),
    "ssh_execute": ("Execute an authorized remote command on a chat-owned session; never put credentials in commands.",
                    {"session_id": STR, "command": STR, "timeout": INT}, ("session_id", "command")),
    "ssh_upload": ("Upload an authorized workspace file via SFTP.",
                   {"session_id": STR, "path": STR, "remote_path": STR, "timeout": INT},
                   ("session_id", "path", "remote_path")),
    "ssh_download": ("Download via SFTP into a new authorized workspace file; no overwrite.",
                     {"session_id": STR, "path": STR, "remote_path": STR, "timeout": INT},
                     ("session_id", "path", "remote_path")),
    "ssh_connections_list": ("List only this chat's current SSH sessions.", {}, ()),
    "ssh_logs": ("Read this chat's filtered connection event metadata.", {}, ()),
}
SSH_NAMES = frozenset(SSH_SPECS)
SSH_READ = frozenset(("ssh_servers_list", "ssh_connections_list", "ssh_logs", "ssh_server_probe"))
SSH_REVERSIBLE = frozenset(("ssh_manager_open", "ssh_server_add", "ssh_server_edit", "ssh_server_remove",
                            "ssh_test_connection", "ssh_connect", "ssh_disconnect"))
SSH_EFFECTFUL = SSH_NAMES - SSH_READ - SSH_REVERSIBLE


@dataclass(frozen=True)
class _Admission:
    context: ConnectionContext
    operation: str
    args: dict


@dataclass(frozen=True)
class _Decision:
    allowed: bool
    # Internal admission marker, not a grant or broker identity.
    admission_verified: bool


_current = ContextVar("ssh_native_admission", default=None)


def _admitted(**request):
    admission = _current.get()
    if admission is None:
        return _Decision(False, False)
    context = admission.context
    if (request.get("chat_id"), request.get("task_id"), request.get("task_revision"),
        request.get("action_id")) != (context.chat_id, context.task_id,
                                      context.task_revision, context.action_id):
        return _Decision(False, False)
    arguments = request.get("arguments") or {}
    operation = arguments.get("operation")
    allowed = operation == admission.operation
    if admission.operation == "ssh_test_connection":
        allowed = operation in ("ssh_connect", "ssh_disconnect")
    for key in ("server_id", "session_id", "command", "remote_path"):
        if key in admission.args and arguments.get(key) != admission.args[key]:
            allowed = False
    return _Decision(bool(allowed), bool(allowed))


class SSHRuntime:
    def __init__(self, root=None, *, enrollment=None, manager=None, open_manager=None):
        self.local = enrollment or LocalSSHEnrollment(root)
        self._lock = threading.RLock()
        self._open_manager = open_manager
        self.manager = manager or SSHSessionManager(
            self.local.store, self.local.vault.authenticate_local, self._sanitize,
            authorize=_admitted)
        atexit.register(self.manager.close_all)
        self._reaper_stop=threading.Event()
        self._reaper=threading.Thread(target=self._reap,daemon=True,name="ssh-session-reaper")
        self._reaper.start()

    def _reap(self):
        while not self._reaper_stop.wait(1):
            try:self.manager.reap_invalid()
            except Exception:pass

    def _sanitize(self, server, payload):
        # Credential redaction occurs before native task evidence or logs.
        return self.local.vault.sanitize_output(server, payload)

    def _log(self, context, name, state, target=None):
        # Fixed metadata fields only. No command/output/secret or paths.
        record = {"time": utc_now(), "chat_id": context.chat_id,
                  "task_id": context.task_id, "operation": name, "state": state}
        if isinstance(target, str) and len(target) <= 64 and target.isalnum():
            record["target_id"] = target
        path = self.local.root / "logs" / "events.jsonl"
        try:
            with self._lock:
                if path.is_symlink() or path.parent.is_symlink() or path.parent.is_junction():
                    return False
                if path.exists() and path.stat().st_size > 2_000_000:
                    path.replace(path.with_name("events.previous.jsonl"))
                with path.open("a", encoding="utf-8") as file:
                    file.write(json.dumps(record,ensure_ascii=True)+"\n")
            return True
        except OSError:
            return False

    def _logs(self, chat_id):
        path = self.local.root / "logs" / "events.jsonl"
        if not path.is_file():
            return {"events": []}
        with self._lock:
            rows = []
            with path.open("r", encoding="utf-8") as file:
                for line in file:
                    try:
                        item = json.loads(line)
                    except ValueError:
                        continue
                    if (isinstance(item,dict) and item.get("chat_id")==chat_id
                        and item.get("operation") in SSH_NAMES
                        and re.fullmatch(r"[a-zA-Z0-9_]{1,80}",str(item.get("state","")))
                        and re.fullmatch(r"[a-f0-9]{32}",str(item.get("task_id","")))):
                        row={k:item[k] for k in ("time","task_id","operation","state") if k in item}
                        if re.fullmatch(r"[a-zA-Z0-9_-]{1,64}",str(item.get("target_id",""))):
                            row["target_id"]=item["target_id"]
                        rows.append(row)
            return {"events": rows[-100:]}

    def run_after_native_gate(self, context, name, args, *, workspace=None,
                              resolve_path=None, cancelled=lambda: False):
        """Internal caller: ToolRunner after its successful ordinary policy gate.
        Never expose this method as a raw HTTP endpoint or accept admission from
        an external caller. Existing task scope/schema checking stays upstream.
        """
        if not isinstance(context, ConnectionContext) or name not in SSH_NAMES:
            raise SSHConnectionError("invalid_native_ssh_action")
        args = dict(args)
        token = _current.set(_Admission(context, name, args))
        try:
            result = self._operate(context, name, args, workspace, resolve_path, cancelled)
            if name not in SSH_READ:
                result["audit_log_recorded"]=self._log(context,name,result.get("state","returned"),
                          args.get("server_id") or args.get("session_id"))
            return result
        except (SSHConnectionError, SSHAllowError) as error:
            code = str(error)
            if not code or len(code) > 80 or not all(c.isalnum() or c == "_" for c in code):
                code = "ssh_operation_failed"
            if name not in SSH_READ:
                self._log(context, name, code)
            return {"state": "failed", "error": code, "task_id": context.task_id}
        except Exception:
            if name not in SSH_READ:
                self._log(context, name, "ssh_operation_failed")
            return {"state": "failed", "error": "ssh_operation_failed", "task_id": context.task_id}
        finally:
            _current.reset(token)

    def _operate(self, context, name, args, workspace, resolve_path, cancelled):
        if name == "ssh_servers_list":
            return {"servers": self.local.owner_records()}
        if name == "ssh_server_probe":
            from .ssh_local import probe_host_key
            record = next((s for s in self.local.owner_records() if s["id"] == args["server_id"]), None)
            if record is None:
                raise SSHConnectionError("server_not_authorized")
            key = probe_host_key(record["host"], record["port"])
            return {"state": "host_key_observed", "server_id": record["id"],
                    "host": key["host"], "port": key["port"], "fingerprint": key["fingerprint"],
                    "key_type": key["key_type"], "authenticated": False,
                    "matches_approved_key": bool(record["fingerprint"] and record["fingerprint"] == key["fingerprint"])}
        if name == "ssh_connections_list":
            return {"connections": self.manager.connections(context.chat_id)}
        if name == "ssh_logs":
            return self._logs(context.chat_id)
        if name in ("ssh_manager_open", "ssh_server_add", "ssh_server_edit", "ssh_server_remove"):
            if self._open_manager is None:
                raise SSHConnectionError("native_ssh_manager_unavailable")
            # No credential fields. A desktop request does not imply approval.
            data = {"operation": name}
            if name == "ssh_server_add":
                host = normalize_host(args["host"])
                port = args.get("port", 22)
                if type(port) is not int or not 1 <= port <= 65535:
                    raise SSHConnectionError("invalid_port")
                username=args["username"]
                label=args.get("name",host)
                if not isinstance(username,str) or not re.fullmatch(r"[a-zA-Z0-9_.-]{1,128}",username):
                    raise SSHConnectionError("invalid_username")
                if not isinstance(label,str) or len(label)>128 or any(ord(c)<32 for c in label):
                    raise SSHConnectionError("invalid_name")
                data.update(host=host, username=username, port=port, name=label)
            elif name in ("ssh_server_edit", "ssh_server_remove"):
                if not any(s["id"] == args["server_id"] for s in self.local.store.list_public()):
                    raise SSHConnectionError("server_not_authorized")
                data["server_id"] = args["server_id"]
                if name == "ssh_server_edit":
                    action = args.get("action", "edit")
                    if action not in EDIT_ACTIONS or set(args) - (EDIT_FIELDS | {"server_id", "action"}):
                        raise SSHConnectionError("invalid_ssh_edit")
                    changes = {k: args[k] for k in EDIT_FIELDS if k in args}
                    if action != "edit" and changes:
                        raise SSHConnectionError("invalid_ssh_edit")
                    if "host" in changes:
                        changes["host"] = normalize_host(changes["host"])
                    if "port" in changes and (type(changes["port"]) is not int or not 1 <= changes["port"] <= 65535):
                        raise SSHConnectionError("invalid_port")
                    if "username" in changes and (not isinstance(changes["username"], str) or not re.fullmatch(r"[a-zA-Z0-9_.-]{1,128}", changes["username"])):
                        raise SSHConnectionError("invalid_username")
                    if "name" in changes and (not isinstance(changes["name"], str) or not changes["name"].strip() or len(changes["name"]) > 128 or any(ord(c)<32 for c in changes["name"])):
                        raise SSHConnectionError("invalid_name")
                    if "enabled" in changes and type(changes["enabled"]) is not bool:
                        raise SSHConnectionError("invalid_enabled")
                    if "authentication" in changes and changes["authentication"] not in ("password", "key"):
                        raise SSHConnectionError("invalid_authentication")
                    data.update(changes, action=action)
            receipt = self._open_manager(data)
            if not receipt.get("requested"):
                raise SSHConnectionError("native_ssh_manager_unavailable")
            return {"state": "local_confirmation_required", "requested": True,
                    "ui_request_verified": True, "enrollment_completed": False}
        if name in ("ssh_test_connection", "ssh_connect"):
            result = self.manager.connect(args["server_id"], context)
            if name == "ssh_test_connection":
                self.manager.disconnect(result["session_id"], context)
                return {"state": "completed", "authenticated": True, "server_id": args["server_id"]}
            return result
        if name == "ssh_disconnect":
            return self.manager.disconnect(args["session_id"], context)
        if name == "ssh_execute":
            return self.manager.execute(args["session_id"], context, args["command"],
                                        timeout=args.get("timeout", 60), cancelled=cancelled)
        if name in ("ssh_upload", "ssh_download"):
            if resolve_path is None or workspace is None:
                raise SSHConnectionError("local_filesystem_guard_required")
            path = Path(resolve_path(args["path"])).resolve()
            root = Path(workspace).resolve()
            if not path.is_relative_to(root) or path.is_relative_to(self.local.root.resolve()):
                raise SSHConnectionError("local_path_not_authorized")
            if name == "ssh_upload" and not path.is_file():
                raise SSHConnectionError("local_file_not_found")
            if name == "ssh_download" and (path.exists() or not path.parent.is_dir()):
                raise SSHConnectionError("download_target_exists_or_invalid")
            self.manager._get(args["session_id"],context)
            if name=="ssh_upload":
                with path.open("rb") as file:
                    return self.manager.transfer(args["session_id"],context,direction="upload",
                        local_file=file,local_scope=str(path),remote_path=args["remote_path"],
                        timeout=args.get("timeout",60),cancelled=cancelled)
            import tempfile,os
            pending=None
            try:
                with tempfile.NamedTemporaryFile(mode="wb",prefix=".sshdownload-",dir=path.parent,delete=False) as file:
                    pending=Path(file.name)
                    result=self.manager.transfer(args["session_id"],context,direction="download",
                        local_file=file,local_scope=str(path),remote_path=args["remote_path"],
                        timeout=args.get("timeout",60),cancelled=cancelled)
                if result.get("state")=="completed":
                    # Windows rename fails if a target appeared concurrently.
                    os.rename(pending,path)
                    pending=None
                else:
                    result["local_partial_removed"]=True
                return result
            finally:
                if pending is not None:pending.unlink(missing_ok=True)
        raise SSHConnectionError("unknown_native_ssh_action")

def open_native_manager(data):
    import subprocess,sys
    from uuid import uuid4
    from . import desktop_runtime
    from . import service_health as health
    request=desktop_runtime.open_desktop('ssh-manager:'+uuid4().hex,show=True)
    if not request.get('ready'):
        raise SSHConnectionError('native_ssh_manager_unavailable')
    result=subprocess.run([sys.executable,'-m','hub.browser_ipc','--ssh-manager',
                          json.dumps(data,ensure_ascii=True)],
        cwd=health.SOURCE,capture_output=True,text=True,timeout=15,
        creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    if result.returncode:raise SSHConnectionError('native_ssh_manager_unavailable')
    return json.loads(result.stdout)
