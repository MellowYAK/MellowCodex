"""Strict SSHALLOW metadata. No credentials, network connections or MCP authority.

Only the owner-authenticated enrollment service may call write operations.
Remote actions must pass the existing native task runner gate.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import ipaddress
import json
import os
import re
import tempfile
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock

_ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}\Z")
_USER = re.compile(r"[a-zA-Z0-9_.-]{1,128}\Z")
_DNS_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z")
_REF = re.compile(r"[a-f0-9]{32}\Z")
_FINGERPRINT = re.compile(r"SHA256:[A-Za-z0-9+/]{43}\Z")
_FIELDS = frozenset(("id", "name", "host", "port", "username", "authentication",
                     "credential_ref", "fingerprint", "enabled", "added_at",
                     "last_connected_at"))


class SSHAllowError(ValueError):
    """Stable non-sensitive validation error."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def normalize_host(host: str) -> str:
    if not isinstance(host, str) or not host or len(host) > 253 or host != host.strip():
        raise SSHAllowError("invalid_host")
    if "%" in host:
        raise SSHAllowError("invalid_host")
    try:
        return str(ipaddress.ip_address(host))
    except ValueError:
        pass
    try:
        normalized = host.rstrip(".").encode("idna").decode("ascii").lower()
    except (UnicodeError, ValueError):
        raise SSHAllowError("invalid_host") from None
    if not normalized or len(normalized) > 253 or not all(
        _DNS_LABEL.fullmatch(label) for label in normalized.split(".")
    ):
        raise SSHAllowError("invalid_host")
    return normalized


def fingerprint_sha256(public_key_blob: bytes) -> str:
    if not isinstance(public_key_blob, bytes) or not public_key_blob:
        raise SSHAllowError("invalid_host_key")
    return "SHA256:" + base64.b64encode(hashlib.sha256(public_key_blob).digest()).decode("ascii").rstrip("=")


def verify_host_key(expected: str, public_key_blob: bytes) -> None:
    if not isinstance(expected, str) or not _FINGERPRINT.fullmatch(expected):
        raise SSHAllowError("host_key_unapproved")
    if not hmac.compare_digest(expected, fingerprint_sha256(public_key_blob)):
        raise SSHAllowError("host_key_changed")


def _timestamp(value: str | None, *, optional: bool = False) -> None:
    if optional and value is None:
        return
    if not isinstance(value, str) or len(value) > 40:
        raise SSHAllowError("invalid_timestamp")
    try:
        stamp = datetime.fromisoformat(value)
        if stamp.tzinfo is None:
            raise ValueError()
    except ValueError:
        raise SSHAllowError("invalid_timestamp") from None


@dataclass(frozen=True, slots=True)
class SSHServer:
    id: str
    name: str
    host: str
    username: str
    authentication: str
    credential_ref: str
    added_at: str
    port: int = 22
    fingerprint: str | None = None
    enabled: bool = False
    last_connected_at: str | None = None

    def __post_init__(self):
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SSHAllowError("invalid_id")
        if not isinstance(self.name, str) or not self.name.strip() or len(self.name) > 128 or any(ord(c) < 32 for c in self.name):
            raise SSHAllowError("invalid_name")
        object.__setattr__(self, "host", normalize_host(self.host))
        if not isinstance(self.username, str) or not _USER.fullmatch(self.username):
            raise SSHAllowError("invalid_username")
        if type(self.port) is not int or not 1 <= self.port <= 65535:
            raise SSHAllowError("invalid_port")
        if self.authentication not in ("password", "key"):
            raise SSHAllowError("invalid_authentication")
        if not isinstance(self.credential_ref, str) or not _REF.fullmatch(self.credential_ref):
            raise SSHAllowError("invalid_credential_reference")
        if type(self.enabled) is not bool:
            raise SSHAllowError("invalid_enabled")
        if self.fingerprint is not None and (not isinstance(self.fingerprint, str) or not _FINGERPRINT.fullmatch(self.fingerprint)):
            raise SSHAllowError("invalid_fingerprint")
        if self.enabled and self.fingerprint is None:
            raise SSHAllowError("host_key_unapproved")
        _timestamp(self.added_at)
        _timestamp(self.last_connected_at, optional=True)

    @classmethod
    def from_record(cls, value: dict) -> SSHServer:
        if not isinstance(value, dict) or not set(value) <= _FIELDS:
            raise SSHAllowError("invalid_server_record")
        try:
            return cls(**value)
        except TypeError:
            raise SSHAllowError("invalid_server_record") from None

    def public(self) -> dict:
        # References are not credentials, but callers need not receive vault lookup handles.
        result = asdict(self)
        result.pop("credential_ref")
        return result


def default_ssh_root() -> Path:
    local = os.environ.get("LOCALAPPDATA")
    if os.name != "nt" or not local:
        raise SSHAllowError("windows_local_appdata_required")
    return Path(local) / "MellowCodex" / "SSH"


class SSHAllowStore:
    """Single owner-service writer, thread-safe, atomic metadata replacement."""

    def __init__(self, root: Path):
        self.root = Path(root)
        self.path = self.root / "SSHALLOW.json"
        self._lock = RLock()

    def _load(self) -> dict[str, SSHServer]:
        if not self.path.exists():
            return {}
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or set(data) != {"schema", "servers"} or data["schema"] != 1 or not isinstance(data["servers"], list):
                raise SSHAllowError("invalid_allowlist")
            servers = [SSHServer.from_record(item) for item in data["servers"]]
            result = {server.id: server for server in servers}
            if len(result) != len(servers) or len({(s.host, s.port, s.username) for s in servers}) != len(servers):
                raise SSHAllowError("duplicate_server")
            return result
        except (OSError, UnicodeError, json.JSONDecodeError):
            raise SSHAllowError("allowlist_unavailable") from None

    def _save(self, entries: dict[str, SSHServer]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        fd, name = tempfile.mkstemp(prefix=".sshallow-", suffix=".tmp", dir=self.root)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                json.dump({"schema": 1, "servers": [asdict(s) for s in entries.values()]}, file, ensure_ascii=False, indent=2)
                file.flush()
                os.fsync(file.fileno())
            os.replace(name, self.path)
        finally:
            if os.path.exists(name):
                os.unlink(name)

    def list_public(self) -> list[dict]:
        with self._lock:
            return [server.public() for server in self._load().values()]

    def resolve_enabled(self, server_id: str) -> SSHServer:
        with self._lock:
            server = self._load().get(server_id)
            if server is None or not server.enabled:
                raise SSHAllowError("server_not_authorized")
            return server

    def owner_save(self, server: SSHServer) -> None:
        """Internal owner-enrollment entry point, never expose directly to MCP."""
        if not isinstance(server, SSHServer):
            raise SSHAllowError("invalid_server_record")
        with self._lock:
            entries = self._load()
            if any(s.id != server.id and (s.host, s.port, s.username) == (server.host, server.port, server.username) for s in entries.values()):
                raise SSHAllowError("duplicate_server")
            entries[server.id] = server
            self._save(entries)

    def owner_revoke(self, server_id: str) -> None:
        with self._lock:
            entries = self._load()
            if server_id not in entries:
                raise SSHAllowError("server_not_authorized")
            entries[server_id] = replace(entries[server_id], enabled=False)
            self._save(entries)

    def owner_remove(self, server_id: str) -> None:
        with self._lock:
            entries = self._load()
            if server_id not in entries:
                raise SSHAllowError("server_not_authorized")
            del entries[server_id]
            self._save(entries)

    def mark_connected(self, expected: SSHServer) -> None:
        with self._lock:
            entries = self._load()
            current = entries.get(expected.id)
            if current != expected or not current.enabled:
                raise SSHAllowError("server_authorization_changed")
            entries[expected.id] = replace(current, last_connected_at=utc_now())
            self._save(entries)
