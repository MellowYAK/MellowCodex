"""Windows user-scope DPAPI adapter for the protected SSH engine.

The storage adapter is supplied by the local SSH engine. This module does not
create a new authorization mechanism. Nothing here is registered as an MCP tool.
"""
from __future__ import annotations

import io
import json
import re
from typing import Protocol

from .ssh_allow import SSHServer
from .ssh_transport import authenticate_key, authenticate_password


class SSHVaultError(RuntimeError):
    """Non-sensitive error; never embeds credentials or platform errors."""


class ProtectedSealedStore(Protocol):
    """Opaque encrypted blob I/O inside the existing protected local boundary."""
    def put(self, ref: str, sealed: bytes) -> None: ...
    def get(self, ref: str) -> bytes: ...
    def delete(self, ref: str) -> None: ...


_REF = re.compile(r"[a-f0-9]{32}\Z")
_MAX_SECRET = 256 * 1024
_UI_FORBIDDEN = 1


def _ref(value: str) -> str:
    if not isinstance(value, str) or not _REF.fullmatch(value):
        raise SSHVaultError("invalid_credential_reference")
    return value


class WindowsUserDPAPI:
    """Use the current Windows user context; never machine-scope encryption."""

    @staticmethod
    def seal(payload: bytes) -> bytes:
        try:
            import win32crypt
            return win32crypt.CryptProtectData(
                payload, "MellowCodex SSH", None, None, None, _UI_FORBIDDEN
            )
        except Exception:
            raise SSHVaultError("credential_encryption_failed") from None

    @staticmethod
    def unseal(payload: bytes) -> bytes:
        try:
            import win32crypt
            _, clear = win32crypt.CryptUnprotectData(
                payload, None, None, None, _UI_FORBIDDEN
            )
            return clear
        except Exception:
            raise SSHVaultError("credential_decryption_failed") from None


def _private_key(pem: str, passphrase: str | None):
    try:
        import paramiko
        for name in ("Ed25519Key", "RSAKey", "ECDSAKey"):
            key_cls = getattr(paramiko, name, None)
            if key_cls is None:
                continue
            try:
                return key_cls.from_private_key(io.StringIO(pem), password=passphrase)
            except Exception:
                continue
    except Exception:
        pass
    raise SSHVaultError("private_key_invalid_or_unsupported")


class SSHCredentialVault:
    """Credential operations for an owner-authenticated, protected local caller.

    There is deliberately no public method that returns a decrypted credential.
    DPAPI is an at-rest Windows account boundary, not isolation from arbitrary
    code executing under the same Windows account.
    """

    def __init__(self, store: ProtectedSealedStore, *, crypto=None):
        self._store = store
        self._crypto = crypto or WindowsUserDPAPI()

    def _enroll(self, ref: str, record: dict) -> None:
        ref = _ref(ref)
        try:
            payload = json.dumps(record, ensure_ascii=False).encode("utf-8")
            if len(payload) > _MAX_SECRET:
                raise SSHVaultError("credential_too_large")
            self._store.put(ref, self._crypto.seal(payload))
        except SSHVaultError:
            raise
        except Exception:
            raise SSHVaultError("credential_storage_failed") from None

    def owner_enroll_password(self, ref: str, password: str) -> None:
        if not isinstance(password, str) or not password:
            raise SSHVaultError("invalid_password")
        self._enroll(ref, {"version": 1, "method": "password", "password": password})

    def owner_enroll_key(self, ref: str, pem: str, passphrase: str | None = None) -> None:
        if not isinstance(pem, str) or not pem or len(pem) > _MAX_SECRET:
            raise SSHVaultError("private_key_invalid_or_unsupported")
        if passphrase is not None and not isinstance(passphrase, str):
            raise SSHVaultError("invalid_key_passphrase")
        # Validate the actual key without writing plaintext to disk.
        _private_key(pem, passphrase)
        self._enroll(ref, {"version": 1, "method": "key", "pem": pem,
                           "passphrase": passphrase})

    def owner_delete(self, ref: str) -> None:
        try:
            self._store.delete(_ref(ref))
        except SSHVaultError:
            raise
        except Exception:
            raise SSHVaultError("credential_storage_failed") from None

    def authenticate_local(self, transport, server: SSHServer) -> None:
        """Called only after exact authorization and server fingerprint check."""
        try:
            sealed = self._store.get(_ref(server.credential_ref))
            if not isinstance(sealed, bytes) or not sealed or len(sealed) > _MAX_SECRET * 2:
                raise SSHVaultError("credential_unavailable")
            data = json.loads(self._crypto.unseal(sealed))
            if not isinstance(data, dict) or data.get("version") != 1 or data.get("method") != server.authentication:
                raise SSHVaultError("credential_method_mismatch")
            if server.authentication == "password":
                if set(data) != {"version", "method", "password"}:
                    raise SSHVaultError("credential_invalid")
                authenticate_password(transport, server.username, data["password"])
            elif server.authentication == "key":
                if set(data) != {"version", "method", "pem", "passphrase"}:
                    raise SSHVaultError("credential_invalid")
                authenticate_key(transport, server.username,
                                 _private_key(data["pem"], data["passphrase"]))
            else:
                raise SSHVaultError("credential_method_mismatch")
        except SSHVaultError:
            raise
        except Exception:
            raise SSHVaultError("credential_authentication_failed") from None


    def sanitize_output(self, server: SSHServer, payload: bytes) -> str:
        """Remove stored credential values before any task evidence is produced."""
        try:
            data = json.loads(self._crypto.unseal(self._store.get(_ref(server.credential_ref))))
            if not isinstance(data, dict) or data.get("method") != server.authentication:
                raise SSHVaultError("credential_method_mismatch")
            values = [data.get("password"), data.get("passphrase"), data.get("pem")]
            if isinstance(data.get("pem"), str):
                values.extend(line for line in data["pem"].splitlines()
                              if line and not line.startswith("-----"))
            for value in sorted((v for v in values if isinstance(v, str) and v), key=len, reverse=True):
                for encoded in (value.encode("utf-8"), value.replace("\n", "\r\n").encode("utf-8")):
                    payload = payload.replace(encoded, b"[REDACTED]")
            text = payload.decode("utf-8", errors="replace")
            text = re.sub(r"-----BEGIN [^-\n]*PRIVATE KEY-----[\s\S]*?(?:-----END [^-\n]*PRIVATE KEY-----|\Z)",
                          "[REDACTED PRIVATE KEY]", text)
            return text
        except Exception:
            raise SSHVaultError("output_redaction_failed") from None
