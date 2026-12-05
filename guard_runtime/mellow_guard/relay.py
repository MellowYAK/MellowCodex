"""Independent, opt-in SSH relay ownership for standalone Mellow Guard.

Never imports Hub. Never adopts or terminates a tunnel owned by Hub or
another Guard instance. Configuration is installed, not an MCP request.
No service is started during import or object construction.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import subprocess
import time
import uuid

from .journal import GuardJournal, read_json, write_json_atomic


class RelayConflict(RuntimeError):
    """Refused an unsafe lifecycle transition without taking an effect."""


def _hash(value: object) -> str:
    return hashlib.sha256(
        json.dumps(value, separators=(",", ":"), ensure_ascii=False).encode()
    ).hexdigest()


@dataclass(frozen=True)
class RelayConfig:
    home: Path
    auth_file: Path
    ssh_executable: Path
    identity_file: Path
    known_hosts: Path
    relay_user: str
    relay_host: str
    enabled: bool = False
    remote_port: int = 18897
    local_port: int = 8896
    max_restarts: int = 3
    restart_window_seconds: int = 300

    def __post_init__(self):
        paths = ("home", "auth_file", "ssh_executable", "identity_file", "known_hosts")
        for name in paths:
            value = Path(getattr(self, name))
            if not value.is_absolute() or value.is_symlink():
                raise ValueError("Installed relay paths must be absolute and not symlinks")
            if (name != "home" and
                (not value.is_file() or value.resolve() != value)):
                raise ValueError("Trusted installed relay file missing: " + name)
        if self.home.resolve().is_symlink():
            raise ValueError("Linked relay home is forbidden")
        if (not isinstance(self.enabled, bool)
            or type(self.remote_port) is not int or self.remote_port != 18897
            or type(self.local_port) is not int or self.local_port not in (8896, 8897)):
            raise ValueError("Installed relay ports must be explicit and pinned")
        if (type(self.max_restarts) is not int or not 0 <= self.max_restarts <= 3
            or type(self.restart_window_seconds) is not int
            or not 60 <= self.restart_window_seconds <= 3600):
            raise ValueError("Invalid bounded relay restart policy")
        # SSH operands have no caller-controlled option syntax or shell.
        if (not isinstance(self.relay_user, str)
            or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]{0,62}", self.relay_user)
            or not isinstance(self.relay_host, str)
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", self.relay_host)
            or ".." in self.relay_host):
            raise ValueError("Unsafe installed relay host/user")

    @classmethod
    def from_env(cls, env=None):
        """Called only by C's installer/service entrypoint, never from MCP input."""
        env = os.environ if env is None else env
        needed = ("MELLOW_GUARD_HOME", "MELLOW_GUARD_AUTH_FILE",
                  "MELLOW_GUARD_RELAY_SSH", "MELLOW_GUARD_RELAY_IDENTITY_FILE",
                  "MELLOW_GUARD_RELAY_KNOWN_HOSTS",
                  "MELLOW_GUARD_RELAY_USER", "MELLOW_GUARD_RELAY_HOST")
        missing = [name for name in needed if not env.get(name)]
        if missing:
            raise ValueError("Missing installed relay settings: " + ", ".join(missing))
        enabled = env.get("MELLOW_GUARD_RELAY_ENABLED", "false").lower()
        if enabled not in ("true", "false"):
            raise ValueError("Relay enabled must be true or false")
        return cls(
            home=Path(env["MELLOW_GUARD_HOME"]),
            auth_file=Path(env["MELLOW_GUARD_AUTH_FILE"]),
            ssh_executable=Path(env["MELLOW_GUARD_RELAY_SSH"]),
            identity_file=Path(env["MELLOW_GUARD_RELAY_IDENTITY_FILE"]),
            known_hosts=Path(env["MELLOW_GUARD_RELAY_KNOWN_HOSTS"]),
            relay_user=env["MELLOW_GUARD_RELAY_USER"],
            relay_host=env["MELLOW_GUARD_RELAY_HOST"],
            enabled=enabled == "true",
            remote_port=int(env.get("MELLOW_GUARD_RELAY_REMOTE_PORT", "18897")),
            local_port=int(env.get("MELLOW_GUARD_RELAY_LOCAL_PORT", "8896")),
            max_restarts=int(env.get("MELLOW_GUARD_RELAY_MAX_RESTARTS", "3")),
        )


class GuardRelay:
    """Fixed SSH relay lifecycle, safe when the Hub process fails import.

    start(), stop(), and reconcile() are internal operations that MUST be
    exposed only via the independently authenticated Guard control API.
    """

    def __init__(self, config: RelayConfig, journal: GuardJournal,
                 *, processes=None, launcher=None, clock=None):
        self.config = config
        self.journal = journal
        if processes is None:
            import psutil
            processes = psutil
        self.processes = processes
        self.launcher = launcher if launcher is not None else subprocess.Popen
        self.clock = clock if clock is not None else time.time
        self.record_path = self.config.home / "state" / "relay-owned.json"
        self.restart_path = self.config.home / "state" / "relay-restarts.json"

    def argv(self) -> tuple[str, ...]:
        cfg = self.config
        # Follows hub/relay.py's verified trust options, using installed paths.
        return (str(cfg.ssh_executable), "-N", "-T",
                "-o", "BatchMode=yes",
                "-o", "StrictHostKeyChecking=yes",
                "-o", "UserKnownHostsFile=" + str(cfg.known_hosts),
                "-o", "ExitOnForwardFailure=yes",
                "-o", "ConnectTimeout=10", "-o", "ConnectionAttempts=1",
                "-o", "ServerAliveInterval=20", "-o", "ServerAliveCountMax=3",
                "-i", str(cfg.identity_file),
                "-R", "127.0.0.1:" + str(cfg.remote_port) +
                ":127.0.0.1:" + str(cfg.local_port),
                cfg.relay_user + "@" + cfg.relay_host)

    def _key(self) -> bytes:
        key = self.config.auth_file.read_bytes().strip()
        if len(key) < 32:
            raise RelayConflict("Installed Guard identity secret invalid")
        return key

    def _write_signed(self, path: Path, body: dict):
        raw = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
        mac = hmac.new(self._key(), raw, hashlib.sha256).hexdigest()
        write_json_atomic(path, dict(body, mac=mac))

    def _read_signed(self, path: Path):
        if not path.exists():
            return None
        if path.is_symlink():
            raise RelayConflict("Relay ownership file is symlinked")
        item = read_json(path)
        mac = item.pop("mac", None)
        raw = json.dumps(item, sort_keys=True, separators=(",", ":")).encode()
        expected = hmac.new(self._key(), raw, hashlib.sha256).hexdigest()
        if not isinstance(mac, str) or not hmac.compare_digest(mac, expected):
            raise RelayConflict("Relay ownership record changed")
        return item

    def _is_ssh(self, process) -> bool:
        try:
            return Path(process.exe()).resolve() == self.config.ssh_executable.resolve()
        except (OSError, self.processes.Error):
            # Unobservable processes cannot be classified as ours.
            return False

    def _forwards_remote_port(self, argv) -> bool:
        for index, word in enumerate(argv):
            if word == "-R" and index + 1 < len(argv):
                value = argv[index + 1]
            elif word.startswith("-R") and len(word) > 2:
                value = word[2:]
            else:
                continue
            # Covers both current 18897->8897 and proposed 18897->8896.
            if (value.startswith("127.0.0.1:" + str(self.config.remote_port) + ":")
                or value.startswith(str(self.config.remote_port) + ":")
                or value == str(self.config.remote_port)):
                return True
        return False

    def _forwarders(self):
        found = []
        try:
            processes = self.processes.process_iter()
        except (OSError, self.processes.Error) as exc:
            raise RelayConflict("Cannot verify relay process ownership") from exc
        for process in processes:
            try:
                # An SSH executable from a different installed path may still
                # own the SAME remote forward. Treat it as a foreign owner,
                # never as a process to terminate.
                try:
                    name = Path(process.exe()).name.lower()
                except (OSError, self.processes.Error):
                    name = ""
                if (name in ("ssh", "ssh.exe")
                    or self._is_ssh(process)):
                    if self._forwards_remote_port(process.cmdline()):
                        found.append(process)
            except (OSError, self.processes.Error) as exc:
                raise RelayConflict("Cannot verify competing SSH ownership") from exc
        return found

    def _match(self, record, process) -> bool:
        if not record or not process:
            return False
        try:
            return (process.pid == record["pid"]
                    and abs(process.create_time() - record["created"]) < 0.01
                    and self._is_ssh(process)
                    and tuple(process.cmdline()) == self.argv()
                    and record["argv_sha256"] == _hash(list(self.argv()))
                    and record["remote_port"] == self.config.remote_port)
        except (KeyError, TypeError, OSError, self.processes.Error):
            return False

    def _owned(self, record, forwarders):
        matched = [p for p in forwarders if self._match(record, p)]
        if len(matched) == 1 and len(forwarders) == 1:
            return matched[0]
        return None

    def status(self) -> dict:
        """Read-only. Unknown or stale owners are never silently adopted."""
        with self.journal.lock():
            return self._status()

    def _status(self):
        record = self._read_signed(self.record_path)
        forwarders = self._forwarders()
        owned = self._owned(record, forwarders)
        if forwarders and not owned:
            return {"state": "handover_required", "owned": False,
                    "reason": "Another SSH process forwards the installed remote port"}
        if owned:
            return {"state": "running", "owned": True, "pid": owned.pid,
                    "run_id": record["run_id"]}
        if record:
            return {"state": "stopped", "owned": False, "last_run_id": record["run_id"]}
        return {"state": "disabled" if not self.config.enabled else "stopped",
                "owned": False}

    def handover_status(self) -> dict:
        return self.status()

    def _restart_budget(self):
        saved = self._read_signed(self.restart_path) or {"at": []}
        window = self.clock() - self.config.restart_window_seconds
        history = [v for v in saved["at"] if type(v) in (int, float) and v >= window]
        if len(history) >= self.config.max_restarts:
            raise RelayConflict("Relay restart budget exhausted")
        return history

    def start(self) -> dict:
        """Explicit start only. No SSH process starts if competing ownership exists."""
        with self.journal.lock():
            if not self.config.enabled:
                return {"state": "disabled", "owned": False}
            current = self._status()
            if current["state"] in ("running", "handover_required"):
                return current
            record = self._read_signed(self.record_path)
            history = self._restart_budget() if record else []
            # Hard fail closed if another process claimed 18897 during inspection.
            if self._forwarders():
                return {"state": "handover_required", "owned": False,
                        "reason": "Remote port already forwarded by another process"}
            argv = self.argv()
            try:
                proc = self.launcher(list(argv), stdin=subprocess.DEVNULL,
                                     stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL,
                                     shell=False,
                                     creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
                instance = {"pid": proc.pid, "created": proc.create_time()
                            if hasattr(proc, "create_time")
                            else self.processes.Process(proc.pid).create_time(),
                            "argv_sha256": _hash(list(argv)),
                            "remote_port": self.config.remote_port,
                            "run_id": uuid.uuid4().hex, "started_at": self.clock()}
                self._write_signed(self.record_path, instance)
                self._write_signed(self.restart_path, {"at": history + [self.clock()]})
            except Exception as exc:
                # Do not kill an unrecorded process: it becomes handover_required.
                raise RelayConflict("SSH start uncertain; inspect handover before retry") from exc
            return self._status()

    def stop(self) -> dict:
        """Only stop the recorded, cryptographically bound exact SSH process."""
        with self.journal.lock():
            record = self._read_signed(self.record_path)
            running = self._forwarders()
            owner = self._owned(record, running)
            if running and not owner:
                return {"state": "handover_required", "owned": False,
                        "reason": "Refusing to terminate an unowned SSH process"}
            if owner is None:
                return self._status()
            try:
                owner.terminate()
                owner.wait(timeout=5)
            except (OSError, self.processes.Error, self.processes.TimeoutExpired) as exc:
                raise RelayConflict("Owned SSH termination uncertain; manual review required") from exc
            return self._status()

    def reconcile(self) -> dict:
        """One bounded explicit restart attempt. Never an autonomous watcher."""
        current = self.status()
        if current["state"] in ("running", "handover_required", "disabled"):
            return current
        return self.start()

def main(argv=None, *, env=None, relay_factory=None, emit=None) -> int:
    """Local installed lifecycle entrypoint for C: python -m mellow_guard.relay.

    Only four fixed operations; no arbitrary SSH options or command strings.
    Callers run under the OS identity permitted to access Guard secrets.
    D's network adapter must implement its own authentication boundary.
    """
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="Standalone Mellow Guard SSH relay")
    parser.add_argument("operation", nargs="?", default="status",
                        choices=("status", "start", "stop", "reconcile"))
    args = parser.parse_args(argv)
    env = os.environ if env is None else env
    emit = print if emit is None else emit
    enabled = env.get("MELLOW_GUARD_RELAY_ENABLED", "false").lower()
    if enabled not in ("true", "false"):
        emit(json.dumps({"state": "error", "reason": "Invalid installed relay enabled flag"}))
        return 2
    configured = all(env.get(key) for key in (
        "MELLOW_GUARD_HOME", "MELLOW_GUARD_AUTH_FILE",
        "MELLOW_GUARD_RELAY_SSH", "MELLOW_GUARD_RELAY_IDENTITY_FILE",
        "MELLOW_GUARD_RELAY_KNOWN_HOSTS",
        "MELLOW_GUARD_RELAY_USER", "MELLOW_GUARD_RELAY_HOST"))
    if not configured and enabled == "false" and args.operation in ("status", "start", "reconcile"):
        # No installed relay identity: disabled, NOT an assertion of tunnel
        # ownership. Never enumerate, adopt or launch a remote SSH process.
        emit(json.dumps({"state": "disabled", "owned": False, "configured": False}))
        return 0
    if not configured:
        emit(json.dumps({"state": "error", "reason": "Installed relay configuration required"}))
        return 2
    try:
        config = RelayConfig.from_env(env)
        relay = (GuardRelay(config, GuardJournal(config.home))
                 if relay_factory is None
                 else relay_factory(config, GuardJournal(config.home)))
        operation = args.operation
        result = (relay.status() if operation == "status"
                  else relay.start() if operation == "start"
                  else relay.stop() if operation == "stop"
                  else relay.reconcile())
        emit(json.dumps(result, sort_keys=True))
        return 4 if result.get("state") == "handover_required" else 0
    except (RelayConflict, ValueError, OSError) as exc:
        emit(json.dumps({"state": "error", "reason": str(exc)[:500]}))
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
