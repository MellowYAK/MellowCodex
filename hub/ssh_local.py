"""Local Windows SSH enrollment and DPAPI storage, with no new broker.

The Windows account is the storage boundary. Dedicated MCP SSH tools must
never expose credential references, blobs or cleartext. Arbitrary code
executing as that same Windows user is outside the DPAPI isolation model.
"""
from __future__ import annotations

import json
import base64
import os
import re
import tempfile
import socket
from pathlib import Path
from threading import RLock
from uuid import uuid4
from dataclasses import replace
from contextlib import contextmanager

from .ssh_allow import (SSHAllowStore, SSHServer, SSHAllowError, default_ssh_root,
                        normalize_host, fingerprint_sha256, utc_now)
from .ssh_vault import SSHCredentialVault, SSHVaultError

_REF = re.compile(r"[a-f0-9]{32}\Z")
_MAX_BLOB = 524288


def _unlinked(path: Path):
    if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
        raise SSHVaultError("linked_ssh_storage")


def _atomic(path: Path, data: bytes):
    _unlinked(path.parent)
    _unlinked(path)
    fd, name = tempfile.mkstemp(prefix=".ssh-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as file:
            file.write(data)
            file.flush()
            os.fsync(file.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


class LocalDPAPIBlobs:
    """Opaque encrypted files; no public enumeration or cleartext retrieval."""

    def __init__(self, root):
        self.root = Path(root) / "vault"
        _unlinked(self.root.parent)
        self.root.mkdir(parents=True, exist_ok=True)
        _unlinked(self.root)

    def _path(self, ref):
        if not isinstance(ref, str) or not _REF.fullmatch(ref):
            raise SSHVaultError("invalid_credential_reference")
        _unlinked(self.root)
        path = self.root / (ref + ".dpapi")
        _unlinked(path)
        return path

    def put(self, ref, sealed):
        if not isinstance(sealed, bytes) or not 0 < len(sealed) <= _MAX_BLOB:
            raise SSHVaultError("invalid_sealed_credential")
        try:
            _atomic(self._path(ref), sealed)
        except SSHVaultError:
            raise
        except OSError:
            raise SSHVaultError("credential_storage_failed") from None

    def get(self, ref):
        try:
            path = self._path(ref)
            with path.open("rb") as file:
                data = file.read(_MAX_BLOB + 1)
            if not 0 < len(data) <= _MAX_BLOB:
                raise SSHVaultError("credential_unavailable")
            return data
        except OSError:
            raise SSHVaultError("credential_unavailable") from None

    def delete(self, ref):
        try:
            self._path(ref).unlink(missing_ok=True)
        except OSError:
            raise SSHVaultError("credential_storage_failed") from None


class LocalSSHAllowStore(SSHAllowStore):
    """Serialize metadata writers across the native desktop and Hub process."""

    def __init__(self, root):
        super().__init__(root)
        _unlinked(self.root)
        self.root.mkdir(parents=True, exist_ok=True)
        _unlinked(self.root)
        _unlinked(self.path)

    @contextmanager
    def writing(self):
        # Existing OS-backed lock helper; released by Windows on process exit.
        from .development.ownership import candidate_owner
        with self._lock, candidate_owner(self.root, "SSH settings"):
            _unlinked(self.path)
            yield

    def _load(self):
        _unlinked(self.path)
        return super()._load()

    def owner_save(self, server):
        with self.writing():
            return super().owner_save(server)

    def owner_revoke(self, server_id):
        with self.writing():
            return super().owner_revoke(server_id)

    def owner_remove(self, server_id):
        with self.writing():
            return super().owner_remove(server_id)

    def mark_connected(self, expected):
        with self.writing():
            return super().mark_connected(expected)


def parse_local_password_line(value):
    """Native masked input only. Never register this helper as an MCP tool."""
    if not isinstance(value, str) or "@" not in value:
        raise SSHAllowError("invalid_local_entry")
    username, remainder = value.split("@", 1)
    if remainder.startswith("["):
        end = remainder.find("]:")
        if end < 0:
            raise SSHAllowError("invalid_local_entry")
        host, password = remainder[1:end], remainder[end+2:]
    else:
        host, separator, password = remainder.partition(":")
        if not separator:
            raise SSHAllowError("invalid_local_entry")
    if not re.fullmatch(r"[a-zA-Z0-9_.-]{1,128}", username) or not password:
        raise SSHAllowError("invalid_local_entry")
    return username, normalize_host(host), password


def probe_host_key(host, port=22, timeout=10):
    """Unauthenticated negotiation, only for local enrollment.
    The result is not trusted until the owner explicitly approves the key.
    """
    host = normalize_host(host)
    if type(port) is not int or not 1 <= port <= 65535:
        raise SSHAllowError("invalid_port")
    sock = transport = None
    try:
        import paramiko
        sock = socket.create_connection((host, port), timeout=timeout)
        transport = paramiko.Transport(sock)
        transport.banner_timeout = timeout
        transport.start_client(timeout=timeout)
        key = transport.get_remote_server_key()
        return {"host": host, "port": port, "fingerprint": fingerprint_sha256(key.asbytes()),
                "key_type": key.get_name(), "public_key": key.get_base64()}
    except Exception:
        raise SSHAllowError("host_key_probe_failed") from None
    finally:
        if transport is not None:
            transport.close()
        if sock is not None:
            sock.close()


class LocalSSHEnrollment:
    """Native UI-only enrollment. Remote callers may request the UI open."""

    def __init__(self, root=None, *, crypto=None):
        self.root = Path(root) if root is not None else default_ssh_root()
        self.store = LocalSSHAllowStore(self.root)
        self._blobs = LocalDPAPIBlobs(self.root)
        self.vault = SSHCredentialVault(self._blobs, crypto=crypto)
        (self.root / "logs").mkdir(exist_ok=True)
        with self.store.writing():
            for name,default in (("settings.json",b'{"schema":1,"storage":"windows-user-dpapi"}\n'),
                                 ("known_hosts",b"")):
                p=self.root/name
                _unlinked(p)
                if not p.exists():_atomic(p,default)

    def owner_records(self):
        with self.store._lock:
            return [{**s.public(), "credential_saved": self._credential_present(s)}
                    for s in self.store._load().values()]

    def _credential_present(self, record):
        try:
            path = self._blobs._path(record.credential_ref)
            return path.is_file() and 0 < path.stat().st_size <= _MAX_BLOB
        except (OSError, SSHVaultError):
            return False

    def _get(self, server_id):
        entry = self.store._load().get(server_id)
        if entry is None:
            raise SSHAllowError("server_not_authorized")
        return entry

    def save(self, *, name, host, port, username, authentication,
             fingerprint, secret=None, passphrase=None, server_id=None,
             enabled=True, public_host_key=None):
        """Save owner-entered credentials, including disabled unverified drafts.
        Reuse requires the same account and unchanged pin or its first approval.
        """
        with self.store.writing():
            entries = self.store._load()
            old = entries.get(server_id) if server_id else None
            if server_id and old is None:
                raise SSHAllowError("server_not_authorized")
            server_id = server_id or uuid4().hex
            reuse = secret is None
            if reuse:
                same_account = old is not None and (
                    normalize_host(host), port, username, authentication
                ) == (old.host, old.port, old.username, old.authentication)
                same_pin = same_account and fingerprint == old.fingerprint
                first_pin = same_account and not old.enabled and old.fingerprint is None and fingerprint is not None
                if not (same_pin or first_pin) or not self._credential_present(old):
                    raise SSHAllowError("credential_reentry_required")
            ref = old.credential_ref if reuse else uuid4().hex
            item = SSHServer(id=server_id, name=name, host=host, port=port,
                             username=username, authentication=authentication,
                             credential_ref=ref, fingerprint=fingerprint,
                             enabled=enabled, added_at=old.added_at if old else utc_now(),
                             last_connected_at=old.last_connected_at if old and reuse else None)
            if any(s.id!=item.id and (s.host,s.port)==(item.host,item.port)
                   and s.fingerprint is not None and item.fingerprint is not None
                   and s.fingerprint!=item.fingerprint for s in entries.values()):
                raise SSHAllowError("conflicting_host_fingerprint")
            key_line=None
            if public_host_key is not None:
                try:
                    key_type=public_host_key["key_type"]
                    encoded=public_host_key["public_key"]
                    blob=base64.b64decode(encoded,validate=True)
                    if (not re.fullmatch(r"[a-zA-Z0-9@._+-]{1,128}",key_type)
                        or fingerprint_sha256(blob)!=item.fingerprint):
                        raise ValueError()
                    label=item.host if item.port==22 else f"[{item.host}]:{item.port}"
                    key_line=f"{label} {key_type} {encoded}"
                except Exception:
                    raise SSHAllowError("invalid_host_key") from None
            if any(s.id != item.id and (s.host, s.port, s.username) ==
                   (item.host, item.port, item.username) for s in entries.values()):
                raise SSHAllowError("duplicate_server")
            if not reuse:
                if authentication == "password":
                    self.vault.owner_enroll_password(ref, secret)
                else:
                    self.vault.owner_enroll_key(ref, secret, passphrase)
            entries[item.id] = item
            try:
                self.store._save(entries)
            except Exception:
                if not reuse:
                    self.vault.owner_delete(ref)
                raise
            # SSHALLOW fingerprint is the trust source. known_hosts is a
            # derived OpenSSH-compatible public-key inventory, never a fallback.
            cleanup_pending = False
            if key_line is not None:
                try:
                    target=self.root/"known_hosts"
                    _unlinked(target)
                    label=key_line.split(" ",1)[0]
                    lines=[l for l in target.read_text(encoding="utf-8").splitlines()
                           if l and l.split(" ",1)[0]!=label]
                    _atomic(target,("\n".join(lines+[key_line])+"\n").encode("utf-8"))
                except Exception:
                    cleanup_pending=True
            if old is not None and not reuse:
                try:
                    self.vault.owner_delete(old.credential_ref)
                except SSHVaultError:
                    cleanup_pending = True
            return {**item.public(), "credential_cleanup_pending": cleanup_pending}

    def revoke(self, server_id):
        self.store.owner_revoke(server_id)

    def remove(self, server_id):
        with self.store.writing():
            entries = self.store._load()
            old = entries.get(server_id)
            if old is None:
                raise SSHAllowError("server_not_authorized")
            del entries[server_id]
            self.store._save(entries)
            try:
                self.vault.owner_delete(old.credential_ref)
            except SSHVaultError:
                return {"removed": True, "credential_cleanup_pending": True}
            return {"removed": True, "credential_cleanup_pending": False}
