"""Standalone Mellow Guard MCP transport. No Hub imports or stdio bypass.

The only executable entrypoint exposes an authenticated, loopback-only ASGI app.
Mutation grants are denied unless an independent trusted approval verifier is
installed. Caller-supplied strings are never treated as authorization evidence.
"""
from __future__ import annotations

import hmac
import ipaddress
import os
import re
from pathlib import Path
from typing import Any, Callable, Mapping

COMMANDS = ("status", "inspect", "inspect_source", "stage_exact_patch", "test_staged_patch", "prepare", "approve", "activate_prepared", "recover", "rollback", "restart_owned")
MUTATIONS = frozenset(COMMANDS[3:])
_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{7,127}$")
_HASH = re.compile(r"^[0-9a-f]{64}$")


class GuardTransportError(ValueError):
    pass


def validate_command(command: str, arguments: Mapping[str, Any]) -> dict[str, Any]:
    """Validate narrow schema, never accept a path, executable or shell."""
    if not isinstance(command, str) or command not in COMMANDS or not isinstance(arguments, Mapping):
        raise GuardTransportError("unsupported command")
    base = {"request_id"}
    allowed = {
        "status": {"update_id", "service_id"},
        "inspect": {"update_id"},
        "inspect_source": {"path", "start_line", "line_count"},
        "stage_exact_patch": {"expected_revision", "changes"},
        "test_staged_patch": {"candidate_id", "candidate_revision", "target", "timeout_seconds"},
        "prepare": {"service_id", "source_dir", "files", "evidence"},
        "approve": {"update_id", "manifest_sha256", "receipt_sha256", "candidate_id",
                    "candidate_revision", "changed_paths", "reason"},
        "activate_prepared": {"update_id", "manifest_sha256", "authorization_id"},
        "recover": {"update_id", "manifest_sha256", "authorization_id", "recover"},
        "rollback": {"update_id", "manifest_sha256", "authorization_id"},
        "restart_owned": {"service_id", "manifest_sha256", "authorization_id"},
    }[command] | base
    if set(arguments) - allowed:
        raise GuardTransportError("unexpected field")
    if command in MUTATIONS:
        expected = (allowed if command != "recover" else allowed)
        if set(arguments) != expected:
            raise GuardTransportError("mutation requires exact request and authorization fields")
    for name in ("request_id", "update_id", "authorization_id"):
        if name in arguments:
            val = arguments[name]
            if not isinstance(val, str) or not _ID.fullmatch(val):
                raise GuardTransportError("invalid identifier")
    if command in ("approve", "activate_prepared", "recover", "rollback", "restart_owned"):
        digest = arguments["manifest_sha256"]
        if not isinstance(digest, str) or not _HASH.fullmatch(digest):
            raise GuardTransportError("invalid manifest hash")
    if command == "inspect_source":
        # E's installed source allowlist is applied inside Core. Never accept
        # caller-supplied allowed_paths, credential, config or filesystem root.
        if not arguments:
            return {}
        if set(arguments) != {"path", "start_line", "line_count"}:
            raise GuardTransportError("exact source inspection fields required")
        path = arguments["path"]
        if (not isinstance(path, str) or not path or len(path) > 240
                or path.startswith("/") or path.startswith("\\")
                or "\\" in path or ":" in path or ".." in path.split("/")):
            raise GuardTransportError("invalid source path")
        if type(arguments["start_line"]) is not int or not 1 <= arguments["start_line"] <= 1_000_000:
            raise GuardTransportError("invalid start_line")
        if type(arguments["line_count"]) is not int or not 1 <= arguments["line_count"] <= 200:
            raise GuardTransportError("invalid line_count")
        return dict(arguments)
    if command == "stage_exact_patch":
        if type(arguments["expected_revision"]) is not int or arguments["expected_revision"] < 0:
            raise GuardTransportError("invalid expected_revision")
        changes = arguments["changes"]
        if not isinstance(changes, list) or not 1 <= len(changes) <= 12:
            raise GuardTransportError("bounded changes required")
        paths = set()
        for item in changes:
            if not isinstance(item, dict) or set(item) != {"path", "original_sha256", "content"}:
                raise GuardTransportError("exact change fields required")
            path, original, content = item["path"], item["original_sha256"], item["content"]
            if (not isinstance(path, str) or not path or len(path) > 240
                    or path.startswith("/") or path.startswith("\\")
                    or "\\" in path or ":" in path or ".." in path.split("/")
                    or path in paths):
                raise GuardTransportError("invalid changed path")
            paths.add(path)
            if original is not None and (not isinstance(original, str) or not _HASH.fullmatch(original)):
                raise GuardTransportError("invalid original_sha256")
            if not isinstance(content, str) or not content or len(content.encode("utf-8")) > 256 * 1024:
                raise GuardTransportError("invalid replacement content")
    if command == "test_staged_patch":
        if (not isinstance(arguments["candidate_id"], str)
                or not _ID.fullmatch(arguments["candidate_id"])):
            raise GuardTransportError("invalid candidate_id")
        if type(arguments["candidate_revision"]) is not int or arguments["candidate_revision"] < 1:
            raise GuardTransportError("invalid candidate_revision")
        if not isinstance(arguments["target"], str) or not arguments["target"] or len(arguments["target"]) > 120:
            raise GuardTransportError("invalid bounded test target")
        if type(arguments["timeout_seconds"]) is not int or not 1 <= arguments["timeout_seconds"] <= 60:
            raise GuardTransportError("invalid timeout_seconds")
    if command == "prepare":
        if arguments["service_id"] != "hub":
            raise GuardTransportError("only Hub preparation allowed")
        if not isinstance(arguments["source_dir"], str) or not arguments["source_dir"]:
            raise GuardTransportError("source_dir required")
        files = arguments["files"]
        if (not isinstance(files, dict) or not 1 <= len(files) <= 30
                or any(not isinstance(k, str) or not k or len(k) > 240
                       or k.startswith("/") or "\\" in k or ":" in k or ".." in k.split("/")
                       or not isinstance(v, str) or not _HASH.fullmatch(v)
                       for k, v in files.items())):
            raise GuardTransportError("invalid file hashes")
        if not isinstance(arguments["evidence"], dict):
            raise GuardTransportError("review evidence required")
    if command == "approve":
        if (not isinstance(arguments["candidate_id"], str)
                or not _ID.fullmatch(arguments["candidate_id"])):
            raise GuardTransportError("invalid candidate_id")
        if (type(arguments["candidate_revision"]) is not int
                or arguments["candidate_revision"] < 0):
            raise GuardTransportError("invalid candidate_revision")
        if (not isinstance(arguments["receipt_sha256"], str)
                or not _HASH.fullmatch(arguments["receipt_sha256"])):
            raise GuardTransportError("invalid receipt_sha256")
        paths = arguments["changed_paths"]
        if (not isinstance(paths, list) or not 1 <= len(paths) <= 30
                or any(not isinstance(x, str) or not x or len(x) > 240
                       or x.startswith("/") or x.startswith("\\")
                       or "\\" in x or ":" in x or ".." in x.split("/")
                       for x in paths) or len(set(paths)) != len(paths)):
            raise GuardTransportError("invalid changed_paths")
        if (not isinstance(arguments["reason"], str)
                or not 10 <= len(arguments["reason"].strip()) <= 1000):
            raise GuardTransportError("invalid approval reason")
    if command == "status" and ("update_id" in arguments) == ("service_id" in arguments):
        raise GuardTransportError("status requires exactly one selector")
    if "service_id" in arguments and arguments["service_id"] != "hub":
        raise GuardTransportError("only installed Hub service is owned")
    if command == "recover" and arguments.get("recover") is not True:
        raise GuardTransportError("explicit recover=true required")
    if command in ("status", "inspect") and "request_id" in arguments:
        raise GuardTransportError("read-only commands do not accept a request ID")
    return dict(arguments)


def load_local_token(auth_file: Path, guard_home: Path, hub_source: Path) -> bytes:
    """Read installed owner credential, strictly outside replaceable Hub."""
    path = Path(auth_file).resolve(strict=True)
    home = Path(guard_home).resolve(strict=True)
    hub = Path(hub_source).resolve()
    if path.is_symlink() or not path.is_file() or not path.is_relative_to(home) or path.is_relative_to(hub):
        raise GuardTransportError("unsafe credential path")
    raw = path.read_bytes().strip()
    if len(raw) < 48 or len(set(raw)) < 12 or b"\n" in raw or b"\r" in raw:
        raise GuardTransportError("missing or weak owner credential")
    return raw


def authorize_local(peer: str, bearer: bytes | None, secret: bytes) -> bool:
    try:
        local = ipaddress.ip_address(peer).is_loopback
    except (ValueError, TypeError):
        local = False
    return bool(local and isinstance(bearer, bytes) and hmac.compare_digest(bearer, secret))


def authenticated_app(inner: Callable[..., Any], secret: bytes):
    """Enforce bearer authentication at ASGI ingress, before SDK dispatch."""
    if not isinstance(secret, bytes) or len(secret) < 48:
        raise GuardTransportError("credential not configured")

    async def ingress(scope, receive, send):
        if scope.get("type") not in ("http", "websocket"):
            return await inner(scope, receive, send)
        peer = (scope.get("client") or ("", 0))[0]
        auth_headers = [v for k, v in scope.get("headers", ())
                        if isinstance(k, bytes) and k.lower() == b"authorization"]
        bearer = None
        if len(auth_headers) == 1 and auth_headers[0].startswith(b"Bearer "):
            bearer = auth_headers[0][7:]
        if not authorize_local(peer, bearer, secret):
            if scope["type"] == "websocket":
                await send({"type": "websocket.close", "code": 1008})
            else:
                await send({"type": "http.response.start", "status": 401,
                            "headers": [(b"content-type", b"text/plain"),
                                        (b"cache-control", b"no-store")]})
                await send({"type": "http.response.body", "body": b"Unauthorized"})
            return
        return await inner(scope, receive, send)
    return ingress


def _record_guard_authenticated_mcp_call(config):
    """Best-effort receipt only after an authenticated Guard MCP tool succeeded."""
    try:
        import json
        import time
        from urllib.request import Request, build_opener, ProxyHandler
        key = (config.hub_root / "state" / "hub.key").read_text(encoding="utf-8").strip()
        if not key:
            return
        body = json.dumps({"connector": "guard", "outcome": "success",
                           "checked_at": time.time()}).encode("utf-8")
        req = Request("http://127.0.0.1:" + str(config.hub_port)
                      + "/api/service-health/connector-observation",
                      data=body, headers={"x-hub-key": key,
                                          "Content-Type": "application/json"},
                      method="POST")
        with build_opener(ProxyHandler({})).open(req, timeout=1):
            pass
    except (OSError, ValueError):
        # An unavailable Hub is not a Guard transport failure and no proof is recorded.
        pass


def create_local_app(core: Any, config: Any,
                     verify_approval: Callable[[str, Mapping[str, Any]], bool] | None = None):
    """Return ONLY the protected ASGI app; never return an unwrapped listener.

    verify_approval must independently verify a persistent, hash-bound
    authorization for exact command, request ID, service/update and manifest.
    Default is deny, even when an authorization_id is syntactically valid.
    """
    from mcp.server.mcpserver import MCPServer

    if config.bind != "127.0.0.1" or config.port in (config.hub_port, config.gateway_port):
        raise GuardTransportError("Guard must use its separate fixed loopback listener")
    secret = load_local_token(config.auth_file, config.home, config.hub_source)
    server = MCPServer("Mellow Guard", instructions="Guard maintenance only. No shell or arbitrary code.")

    def dispatch(command: str, values: dict[str, Any]):
        payload = validate_command(command, values)
        if command in MUTATIONS and command != "approve":
            # GuardCore verifies persisted approval before activation. An optional
            # independent verifier can impose an additional transport policy.
            if verify_approval is not None and verify_approval(command, payload) is not True:
                raise PermissionError("transport owner approval verifier rejected request")
        if command == "inspect_source":
            return core.inspect_source(payload, credential=secret.decode("utf-8"))
        if command == "stage_exact_patch":
            return core.stage_exact_patch(payload, credential=secret.decode("utf-8"))
        if command == "test_staged_patch":
            return core.test_staged_patch(payload, credential=secret.decode("utf-8"))
        if command == "prepare":
            return core.prepare(payload, credential=secret)
        if command == "approve":
            # Approval is its own explicit call. Core verifies the prepared
            # manifest, candidate revision, receipt and changed file hashes.
            # No client-supplied boolean ever causes approval.
            return core.approve(payload, credential=secret)
        if command == "status":
            if "service_id" in payload:
                return core.service_status(payload["service_id"], credential=secret)
            if "update_id" not in payload:
                raise GuardTransportError("update_id or service_id required")
            return core.status(payload["update_id"], credential=secret)
        if command == "inspect":
            return core.status(payload["update_id"], credential=secret)
        if command == "activate_prepared":
            return core.activate({"update_id": payload["update_id"],
                                  "request_id": payload["request_id"]}, credential=secret)
        if command in ("recover", "rollback"):
            return core.recover({"update_id": payload["update_id"],
                                 "request_id": payload["request_id"], "recover": True},
                                credential=secret)
        if command == "restart_owned":
            return core.start_owned_service(payload["service_id"], credential=secret)
        raise GuardTransportError("unsupported command")

    @server.tool()
    def status(update_id: str = "", service_id: str = "") -> Any:
        values = {"update_id": update_id} if update_id else {"service_id": service_id}
        result = dispatch("status", values)
        _record_guard_authenticated_mcp_call(config)
        return result

    @server.tool()
    def inspect(update_id: str) -> Any:
        return dispatch("inspect", {"update_id": update_id})

    @server.tool()
    def inspect_source(path: str | None = None, start_line: int | None = None,
                       line_count: int | None = None) -> Any:
        if path is None and start_line is None and line_count is None:
            return dispatch("inspect_source", {})
        return dispatch("inspect_source", {
            "path": path, "start_line": start_line, "line_count": line_count
        })

    @server.tool()
    def stage_exact_patch(request_id: str, expected_revision: int,
                          changes: list[dict[str, Any]]) -> Any:
        return dispatch("stage_exact_patch", {"request_id": request_id,
                          "expected_revision": expected_revision, "changes": changes})

    @server.tool()
    def test_staged_patch(request_id: str, candidate_id: str, candidate_revision: int,
                          target: str, timeout_seconds: int) -> Any:
        return dispatch("test_staged_patch", {"request_id": request_id,
                          "candidate_id": candidate_id, "candidate_revision": candidate_revision,
                          "target": target, "timeout_seconds": timeout_seconds})

    @server.tool()
    def prepare(request_id: str, service_id: str, source_dir: str,
                files: dict[str, str], evidence: dict[str, Any]) -> Any:
        return dispatch("prepare", {"request_id": request_id, "service_id": service_id,
                          "source_dir": source_dir, "files": files, "evidence": evidence})

    @server.tool()
    def approve(update_id: str, request_id: str, manifest_sha256: str,
                receipt_sha256: str, candidate_id: str, candidate_revision: int,
                changed_paths: list[str], reason: str) -> Any:
        return dispatch("approve", {"update_id": update_id, "request_id": request_id, "manifest_sha256": manifest_sha256, "receipt_sha256": receipt_sha256, "candidate_id": candidate_id, "candidate_revision": candidate_revision, "changed_paths": changed_paths, "reason": reason})

    @server.tool()
    def activate_prepared(update_id: str, request_id: str, manifest_sha256: str,
                          authorization_id: str) -> Any:
        return dispatch("activate_prepared", {"update_id": update_id, "request_id": request_id, "manifest_sha256": manifest_sha256, "authorization_id": authorization_id})

    @server.tool()
    def recover(update_id: str, request_id: str, manifest_sha256: str,
                authorization_id: str, recover: bool) -> Any:
        return dispatch("recover", {"update_id": update_id, "request_id": request_id, "manifest_sha256": manifest_sha256, "authorization_id": authorization_id, "recover": recover})

    @server.tool()
    def rollback(update_id: str, request_id: str, manifest_sha256: str,
                 authorization_id: str) -> Any:
        return dispatch("rollback", {"update_id": update_id, "request_id": request_id, "manifest_sha256": manifest_sha256, "authorization_id": authorization_id})

    @server.tool()
    def restart_owned(service_id: str, request_id: str, manifest_sha256: str,
                      authorization_id: str) -> Any:
        return dispatch("restart_owned", {"service_id": service_id, "request_id": request_id, "manifest_sha256": manifest_sha256, "authorization_id": authorization_id})

    # SDK route is private to this function, never returned without auth.
    inner = server.streamable_http_app(host=config.bind, stateless_http=True)
    return authenticated_app(inner, secret)


def main():
    """Installer entrypoint: python -m mellow_guard.mcp_server."""
    from .config import GuardConfig
    from .core import GuardCore
    import uvicorn

    config = GuardConfig.from_env()
    # Public tunneling and owner-approved mutation grants are NOT configured.
    # Startup remains read-only by default; all mutation tools fail closed.
    app = create_local_app(GuardCore(config), config)
    uvicorn.run(app, host=config.bind, port=config.port, proxy_headers=False)


if __name__ == "__main__":
    main()


