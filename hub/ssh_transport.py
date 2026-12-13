"""SSH negotiation and authentication boundary for a protected local engine.

No MCP endpoint, vault lookup implementation or remote command dispatch here.
Call only from the owner-approved task path. The caller must supply a local,
protected credential authenticator; credentials never enter the task arguments.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable
import socket

from .ssh_allow import SSHAllowError, SSHAllowStore, SSHServer, verify_host_key


class SSHConnectionError(RuntimeError):
    """Public-safe error; never includes underlying exception text."""


@dataclass(frozen=True, slots=True)
class ConnectionContext:
    chat_id: str
    task_id: str
    task_revision: int
    action_id: str

    def __post_init__(self):
        if not all(isinstance(value, str) and value for value in
                   (self.chat_id, self.task_id, self.action_id)):
            raise SSHConnectionError("task_context_required")
        if type(self.task_revision) is not int or self.task_revision < 0:
            raise SSHConnectionError("task_context_required")


def _default_authorize(**kwargs):
    raise SSHConnectionError("native_task_admission_required")


def _default_transport(sock):
    # Dependency belongs in the reviewed installer lock before deployment.
    import paramiko
    return paramiko.Transport(sock)


def _target(server: SSHServer) -> str:
    host = "[" + server.host + "]" if ":" in server.host else server.host
    return f"ssh://{server.username}@{host}:{server.port}"


def _assert_unchanged(store: SSHAllowStore, original: SSHServer):
    if store.resolve_enabled(original.id) != original:
        raise SSHConnectionError("server_authorization_changed")


def connect_verified(
    store: SSHAllowStore,
    server_id: str,
    context: ConnectionContext,
    authenticate_local: Callable,
    *,
    timeout: float = 15.0,
    authorize: Callable = _default_authorize,
    socket_factory: Callable = socket.create_connection,
    transport_factory: Callable = _default_transport,
):
    """Return an authenticated transport, with host verification before secrets.

    authenticate_local must operate inside the protected credential boundary.
    It must use server.authentication and server.credential_ref, never accept
    credentials from an MCP client, and must not return credential material.
    """
    if not isinstance(context, ConnectionContext) or not callable(authenticate_local):
        raise SSHConnectionError("protected_context_required")
    if not 0 < timeout <= 60:
        raise SSHConnectionError("invalid_timeout")
    try:
        server = store.resolve_enabled(server_id)
    except SSHAllowError as exc:
        raise SSHConnectionError(str(exc)) from None
    try:
        decision = authorize(
            chat_id=context.chat_id, task_id=context.task_id,
            task_revision=context.task_revision, action_id=context.action_id,
            authority="runtime", action="execute.reversible",
            target=_target(server),
            arguments={"operation": "ssh_connect", "server_id": server.id,
                       "fingerprint": server.fingerprint,
                       "authentication": server.authentication},
            risk="REVERSIBLE_ACTION", scope="ssh",
        )
        if not decision.allowed or not decision.admission_verified:
            raise SSHConnectionError("native_task_admission_required")
    except SSHConnectionError:
        raise
    except Exception:
        raise SSHConnectionError("native_task_admission_unavailable") from None

    sock = None
    transport = None
    phase = "network_connection_failed"
    connected = False
    try:
        _assert_unchanged(store, server)
        sock = socket_factory((server.host, server.port), timeout=timeout)
        transport = transport_factory(sock)
        transport.banner_timeout = timeout
        transport.auth_timeout = timeout
        transport.start_client(timeout=timeout)
        phase = "host_key_verification_failed"
        verify_host_key(server.fingerprint, transport.get_remote_server_key().asbytes())
        _assert_unchanged(store, server)
        phase = "authentication_failed"
        authenticate_local(transport, server)
        if not transport.is_authenticated() or not transport.is_active():
            raise SSHConnectionError("authentication_failed")
        _assert_unchanged(store, server)
        store.mark_connected(server)
        connected = True
        return transport
    except SSHAllowError as exc:
        raise SSHConnectionError(str(exc)) from None
    except SSHConnectionError:
        raise
    except Exception:
        raise SSHConnectionError(phase) from None
    finally:
        if not connected:
            if transport is not None:
                try:
                    transport.close()
                except Exception:
                    pass
            if sock is not None:
                try:
                    sock.close()
                except Exception:
                    pass


def authenticate_password(transport, username: str, password: str) -> None:
    """Protected-engine helper. Never call with a task/MCP-supplied password."""
    if not isinstance(password, str) or not password:
        raise SSHConnectionError("authentication_failed")
    try:
        # No interactive fallback, no shell, no command-line arguments.
        transport.auth_password(username, password, fallback=False)
    except Exception:
        raise SSHConnectionError("authentication_failed") from None


def authenticate_key(transport, username: str, key) -> None:
    """Protected-engine helper receiving a locally loaded Paramiko PKey."""
    try:
        transport.auth_publickey(username, key)
    except Exception:
        raise SSHConnectionError("authentication_failed") from None
