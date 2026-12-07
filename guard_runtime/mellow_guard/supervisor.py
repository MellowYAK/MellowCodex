"""Fixed Hub-owned process supervisor with Windows passive-socket compatibility."""
from __future__ import annotations

import json
import hashlib
import hmac
import os
import socket
from pathlib import Path
import subprocess
import time
from urllib.request import build_opener, ProxyHandler

from .config import GuardConfig


class OwnedServices:
    """Inspect/stop/start only the installed Hub service, never arbitrary PIDs."""
    def __init__(self, config: GuardConfig):
        self.config = config
        self.started = []
        self._started_birth = {}
        self._provenance_path = self.config.home / "state" / "supervisor-started.json"
        self._load_provenance()

    def _load_provenance(self):
        """Restore identity, never blindly trust a saved PID."""
        import psutil
        try:
            record = json.loads(self._provenance_path.read_text(encoding="utf-8"))
            signature = record.pop("mac", None)
            if not isinstance(signature, str) or not hmac.compare_digest(signature, self._provenance_mac(record)):
                return
            entries = record["processes"]
            if record.get("schema") != 1 or len(entries) != 2 or record.get("source") != str(self.config.hub_source.resolve()):
                return
            started, births = [], {}
            for entry, command in zip(entries, self._argv()):
                pid, birth = entry["pid"], entry["birth"]
                if type(pid) is not int or type(birth) not in (int, float):
                    return
                proc = psutil.Process(pid)
                if abs(proc.create_time() - birth) > .02 or not self._root_matches(proc, command):
                    return
                started.append(pid)
                births[pid] = birth
            if len(set(started)) == 2:
                self.started, self._started_birth = started, births
        except (OSError, ValueError, KeyError, TypeError, psutil.Error):
            pass

    def _provenance_mac(self, record):
        """Authenticate receipt using the owner-restricted installed Guard secret."""
        key = self.config.auth_file.read_bytes()
        return hmac.new(key, json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8"), hashlib.sha256).hexdigest()

    def _save_provenance(self):
        """Persist launch receipt atomically; socket/HTTP ownership is checked separately."""
        record = {"schema": 1, "source": str(self.config.hub_source.resolve()),
                  "processes": [{"pid": pid, "birth": self._started_birth[pid]} for pid in self.started]}
        record["mac"] = self._provenance_mac(record)
        self._provenance_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self._provenance_path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf-8") as stream:
            json.dump(record, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, self._provenance_path)

    def _clear_provenance(self):
        self._provenance_path.unlink(missing_ok=True)

    def _argv(self):
        base = [str(self.config.hub_python), "-m", "uvicorn"]
        yield base + ["hub.app:app", "--host", "127.0.0.1",
                      "--port", str(self.config.hub_port), "--no-access-log"]
        yield base + ["hub.mcp_gateway:app", "--host", "127.0.0.1",
                      "--port", str(self.config.gateway_port), "--no-access-log"]

    def _root_matches(self, process, command):
        # Windows venv launcher cwd may differ; its exact base-Python child
        # must prove the configured service cwd and command.
        if (Path(process.exe()).resolve() != self.config.hub_python.resolve()
            or tuple(process.cmdline()[1:]) != tuple(command[1:])):
            return False
        if Path(process.cwd()).resolve() == self.config.hub_source.resolve():
            return True
        base = self._base_python()
        return any(
            base is not None and Path(child.exe()).resolve() == base
            and Path(child.cwd()).resolve() == self.config.hub_source.resolve()
            and tuple(child.cmdline()[1:]) == tuple(command[1:])
            and child.create_time() >= process.create_time()
            for child in process.children(recursive=False)
        )

    def owned(self):
        import psutil
        allowed = {tuple(args[1:]) for args in self._argv()}
        result = []
        for process in psutil.process_iter(["pid"]):
            try:
                cmd = process.cmdline()
                if not cmd or process.pid == os.getpid():
                    continue
                if Path(process.exe()).resolve() != self.config.hub_python.resolve():
                    continue
                if tuple(cmd[1:]) in allowed and self._root_matches(process, cmd):
                    result.append(process)
            except (psutil.Error, OSError):
                continue
        return result

    def stop(self):
        import psutil
        roots = self.owned()
        self._clear_provenance()
        self.started = []
        self._started_birth = {}
        targets = list(roots)
        base = self._base_python()
        for root in roots:
            for child in root.children(recursive=True):
                if (base is not None and Path(child.exe()).resolve() == base
                    and Path(child.cwd()).resolve() == self.config.hub_source.resolve()
                    and tuple(child.cmdline()[1:]) == tuple(root.cmdline()[1:])
                    and child.create_time() >= root.create_time()):
                    targets.append(child)
        for proc in targets:
            try:
                proc.terminate()
            except psutil.NoSuchProcess:
                continue
        _, still = psutil.wait_procs(targets, timeout=10)
        if still:
            raise RuntimeError("Owned Hub services did not stop")

    def _assert_launch_ports_free(self):
        """Refuse a second Hub if an existing service owns either port.

        Port/process collisions must be resolved by an independently authorized,
        idle-task-aware owner stop, never by killing unknown processes here.
        """
        import psutil
        ports = {self.config.hub_port, self.config.gateway_port}
        try:
            rows = psutil.net_connections(kind="tcp")
            for row in rows:
                if (row.laddr and row.laddr.port in ports
                        and not row.raddr and row.status in ("LISTEN", "NONE")):
                    raise RuntimeError(
                        f"Guard takeover refused: port {row.laddr.port} already listens; "
                        "stop the verified existing service with owner controls first")
            # Read the same byte used by Hub's sole-runner lock. On Windows a
            # foreign Hub can hold this lock before it binds its listening port.
            # Do not scan inaccessible unrelated system processes or kill any PID.
            if os.name == "nt":
                import msvcrt
                lock_file = self.config.hub_root / "state" / "runner.lock"
                lock_file.parent.mkdir(parents=True, exist_ok=True)
                with lock_file.open("a+b") as handle:
                    handle.seek(0)
                    acquired = False
                    try:
                        try:
                            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                        except OSError as exc:
                            raise RuntimeError(
                                "Guard takeover refused: Hub runner.lock is already held; "
                                "use owner-controlled stop before takeover") from exc
                        acquired = True
                    finally:
                        if acquired:
                            handle.seek(0)
                            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        except (psutil.AccessDenied, OSError) as exc:
            raise RuntimeError("Guard cannot verify exclusive launch ports") from exc

    def start(self):
        if self.owned():
            raise RuntimeError("Unstopped owned Hub service present")
        self._assert_launch_ports_free()
        env = os.environ.copy()
        env["LOCAL_AGENT_ROOT"] = str(self.config.hub_root)
        env["PYTHONUTF8"] = "1"
        log = self.config.home / "state" / "hub-services.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        self.started = []
        self._started_birth = {}
        with log.open("ab") as stream:
            for argv in self._argv():
                child = subprocess.Popen(argv, cwd=self.config.hub_source, env=env,
                    stdin=subprocess.DEVNULL, stdout=stream, stderr=stream,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
                self.started.append(child.pid)
                import psutil
                try:
                    self._started_birth[child.pid] = psutil.Process(child.pid).create_time()
                except (psutil.Error, OSError):
                    # Never trust a PID alone if the launched process disappeared.
                    self._started_birth[child.pid] = None
        self._save_provenance()

    def _base_python(self):
        """The installed virtualenv's own declared base interpreter, not any python.exe."""
        cfg = self.config.hub_python.parent.parent / "pyvenv.cfg"
        if not cfg.is_file():
            return None
        for line in cfg.read_text(encoding="utf-8").splitlines():
            key, sep, value = line.partition("=")
            if sep and key.strip().lower() == "home":
                candidate = Path(value.strip()) / "python.exe"
                if candidate.is_file():
                    return candidate.resolve()
        return None

    @staticmethod
    def _passive(connection, port):
        return bool(
            connection.family == socket.AF_INET
            and connection.type == socket.SOCK_STREAM
            and connection.laddr
            and connection.laddr.ip == "127.0.0.1"
            and connection.laddr.port == port
            and not connection.raddr
            and connection.status in ("LISTEN", "NONE")
        )

    def _verified_listener_owners(self, psutil):
        """Verify passive sockets using process-specific rows and exact ancestry.

        Windows pconn objects do not have .pid; owner is the exact process whose
        net_connections() we invoked. Non-service conhost children are ignored,
        never treated as socket owners.
        """
        argv = list(self._argv())
        if len(self.started) != 2 or len(self._started_birth) != 2:
            return None
        base_python = self._base_python()
        ports = (self.config.hub_port, self.config.gateway_port)
        owners = {}
        try:
            for pid, command, port in zip(self.started, argv, ports):
                parent = psutil.Process(pid)
                birth = self._started_birth.get(pid)
                if birth is None or abs(parent.create_time() - birth) > .02:
                    return None
                if not self._root_matches(parent, command):
                    return None
                trusted = [parent]
                for child in parent.children(recursive=True):
                    # conhost.exe is an ordinary child of Windows venv launchers:
                    # ignore it unless it owns a candidate passive socket.
                    socket_rows = [row for row in child.net_connections(kind="tcp")
                                   if row.laddr and row.laddr.port in ports
                                   and not row.raddr]
                    if not socket_rows:
                        continue
                    if (base_python is None
                        or Path(child.exe()).resolve() != base_python
                        or Path(child.cwd()).resolve() != self.config.hub_source.resolve()
                        or tuple(child.cmdline()[1:]) != tuple(command[1:])
                        or child.create_time() < birth):
                        return None
                    trusted.append(child)
                passive = []
                for process in trusted:
                    for conn in process.net_connections(kind="tcp"):
                        if not conn.laddr or conn.laddr.port not in ports or conn.raddr:
                            # Established/TIME_WAIT HTTP connections are not
                            # passive listeners and are not competing owners.
                            continue
                        if not self._passive(conn, conn.laddr.port):
                            return None
                        passive.append((process.pid, conn.laddr.port))
                if len(passive) != 1 or passive[0][1] != port:
                    return None
                owners[port] = passive[0][0]
            if len(set(owners.values())) != 2:
                return None
            # Corroborate foreign/wildcard passive binds from the global table.
            # pid=0 rows with a nonempty raddr (TIME_WAIT/CLOSING) are ignored.
            for conn in psutil.net_connections(kind="tcp"):
                if (not conn.laddr or conn.laddr.port not in ports
                    or conn.raddr):
                    continue
                if not self._passive(conn, conn.laddr.port):
                    return None
                expected_owner = owners.get(conn.laddr.port)
                # Windows may omit the global PID; direct ownership above is required.
                if conn.pid == 0 and os.name == "nt" and expected_owner:
                    continue
                if conn.pid != expected_owner:
                    return None
            return owners
        except (psutil.Error, OSError, ValueError, AttributeError):
            return None

    def healthy(self) -> bool:
        import psutil
        if len(self.started) != 2:
            return False
        opener = build_opener(ProxyHandler({}))
        # Hub can answer slowly while its startup monitors settle. Keep the
        # exact process/socket checks and require two stable HTTP receipts.
        deadline = time.monotonic() + 90
        stable = None
        while time.monotonic() < deadline:
            try:
                if self._verified_listener_owners(psutil) is None:
                    stable = None
                    time.sleep(.4)
                    continue
                with opener.open("http://127.0.0.1:" + str(self.config.hub_port) + "/", timeout=8) as one:
                    first_status = one.status
                with opener.open("http://127.0.0.1:" + str(self.config.gateway_port) + "/health", timeout=8) as two:
                    second_status = two.status
                if first_status == 200 and second_status == 200:
                    if stable is None:
                        stable = time.monotonic()
                    elif time.monotonic() - stable >= 2:
                        return True
                else:
                    stable = None
            except Exception:
                stable = None
            time.sleep(.4)
        return False

    def observed_service_health(self) -> bool:
        """Verify both existing Hub services without adopting startup ownership.

        Supports only the two exact Hub supervisor launch forms observed in the
        installed system; checks verified executable/parent, cwd, creation time,
        passive socket process identity and live HTTP. This is not authority to
        terminate these processes or an assertion Guard started them.
        """
        import psutil
        base = self._base_python()
        if base is None:
            return False
        expected = {
            self.config.hub_port: (
                "hub.app:app", {"127.0.0.1", "0.0.0.0"}
            ),
            self.config.gateway_port: (
                "hub.mcp_gateway:app", {"127.0.0.1"}
            ),
        }
        if self.config.hub_port == self.config.gateway_port:
            return False

        def evidence():
            rows = [
                row for row in psutil.net_connections(kind="tcp")
                if row.laddr and row.laddr.port in expected
                and not row.raddr and row.status in ("LISTEN", "NONE")
            ]
            if len(rows) != 2:
                return None
            verified = {}
            for row in rows:
                if (row.family != socket.AF_INET
                        or row.type != socket.SOCK_STREAM
                        or not row.pid):
                    return None
                port = row.laddr.port
                app, hosts = expected[port]
                if row.laddr.ip not in hosts or port in verified:
                    return None
                command = [
                    "-m", "uvicorn", app, "--host", row.laddr.ip,
                    "--port", str(port), "--no-access-log"
                ]
                proc = psutil.Process(row.pid)
                parent = proc.parent()
                if parent is None:
                    return None
                if (Path(proc.exe()).resolve() != base
                        or Path(proc.cwd()).resolve() != self.config.hub_source.resolve()
                        or tuple(proc.cmdline()[1:]) != tuple(command)
                        or Path(parent.exe()).resolve() != self.config.hub_python.resolve()
                        or tuple(parent.cmdline()[1:]) != tuple(command)
                        or proc.create_time() < parent.create_time()):
                    return None
                own_rows = [
                    x for x in proc.net_connections(kind="tcp")
                    if x.laddr and x.laddr.port == port
                    and x.laddr.ip == row.laddr.ip
                    and not x.raddr and x.status in ("LISTEN", "NONE")
                ]
                if len(own_rows) != 1:
                    return None
                verified[port] = (proc.pid, proc.create_time(),
                                  parent.pid, parent.create_time())
            return verified if set(verified) == set(expected) else None

        try:
            first = evidence()
            if first is None:
                return False
            opener = build_opener(ProxyHandler({}))
            for index in range(2):
                if evidence() != first:
                    return False
                with opener.open(
                    "http://127.0.0.1:" + str(self.config.hub_port) + "/",
                    timeout=6
                ) as hub:
                    if hub.status != 200:
                        return False
                with opener.open(
                    "http://127.0.0.1:" + str(self.config.gateway_port) + "/health",
                    timeout=6
                ) as gateway:
                    if gateway.status != 200:
                        return False
                if index == 0:
                    time.sleep(.2)
            return evidence() == first
        except Exception:
            return False

    def service_status(self):
        """Report verified service readiness separately from startup provenance."""
        roots = self.owned()
        supervised = self.healthy() if self.started else False
        observed = self.observed_service_health()
        return {
            "service_id": "hub", "owned_pids": [p.pid for p in roots],
            "started_pids": list(self.started),
            "healthy": bool(supervised or observed),
            "supervisor_healthy": bool(supervised),
            "observed_healthy": bool(observed),
            "health_basis": ("supervisor_started" if supervised
                             else "verified_existing_services" if observed
                             else "unverified"),
        }
