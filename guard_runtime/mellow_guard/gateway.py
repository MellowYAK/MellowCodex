"""Independent, fixed-target HTTP/ASGI gateway for Mellow Guard.

No Hub imports. No listener or public tunnel is created here. The existing
SSH reverse tunnel will be migrated by installer/supervisor only after review.
"""
from __future__ import annotations

import ipaddress
from typing import Any, Callable

try:
    import httpx2 as httpx  # C independent 39-pin runtime
except ModuleNotFoundError:
    import httpx  # development-only compatibility

LEGACY_ORIGIN = "http://127.0.0.1:8897"
GUARD_ORIGIN = "http://127.0.0.1:8898"
GUARD_ROUTE = "/guard/mcp"
GUARD_DISCOVERY = frozenset({
    "/.well-known/oauth-protected-resource/guard/mcp",
    "/.well-known/oauth-protected-resource/guard",
    "/.well-known/oauth-authorization-server/guard",
    "/.well-known/openid-configuration/guard",
})
FORWARDED = frozenset({
    b"forwarded", b"x-forwarded-for", b"x-forwarded-host",
    b"x-forwarded-proto", b"x-forwarded-port", b"x-real-ip",
    b"proxy-authorization", b"proxy-authenticate", b"x-original-url",
    b"x-rewrite-url", b"x-hub-key", b"x-guard-key",
})
HOP = frozenset({
    b"connection", b"keep-alive", b"transfer-encoding", b"te",
    b"trailer", b"upgrade", b"proxy-connection",
})
ALLOWED_HOSTS = frozenset({
    "agent.178-128-45-70.sslip.io",
    "server.mellowyak.com",
    "127.0.0.1:8896",
    "localhost:8896",
})
MAX_BODY = 4 * 1024 * 1024


async def respond(send, code: int, body: bytes = b""):
    await send({"type": "http.response.start", "status": code,
                "headers": [(b"content-type", b"text/plain; charset=utf-8"),
                            (b"cache-control", b"no-store")]})
    await send({"type": "http.response.body", "body": body})


def is_guard_route(path: str) -> bool:
    return path == "/guard" or path.startswith("/guard/") or path in GUARD_DISCOVERY


def _validate_request(scope) -> int | None:
    if scope.get("type") != "http":
        return 404
    try:
        if not ipaddress.ip_address((scope.get("client") or ("", 0))[0]).is_loopback:
            return 403
    except (ValueError, TypeError):
        return 403
    if scope.get("method", "").upper() == "CONNECT":
        return 405
    host = [value for name, value in scope.get("headers", ())
            if name.lower() == b"host"]
    if len(host) != 1 or host[0].decode("ascii", errors="ignore").lower() not in ALLOWED_HOSTS:
        return 400
    if scope.get("scheme") not in ("http", "https"):
        return 400
    return None


def _headers(scope, guard: bool, credential: bytes | None) -> list[tuple[str, str]]:
    selected = []
    connection_options = set()
    for k, v in scope.get("headers", ()):
        if k.lower() == b"connection":
            connection_options.update(part.strip().lower() for part in v.split(b","))
    for k, v in scope.get("headers", ()):
        name = k.lower()
        if (name in HOP or name in FORWARDED or name in connection_options
                or name in (b"host", b"accept-encoding")):
            continue
        if guard and name in (b"authorization", b"cookie"):
            continue
        selected.append((name.decode("ascii"), v.decode("latin-1")))
    selected.append(("accept-encoding", "identity"))
    if guard:
        if not credential:
            raise RuntimeError("Guard internal credential unavailable")
        selected.append(("authorization", "Bearer " + credential.decode("ascii")))
    return selected


async def _read_body(receive) -> bytes:
    body = bytearray()
    while True:
        event = await receive()
        if event["type"] == "http.disconnect":
            raise ConnectionError("Request disconnected")
        if event["type"] != "http.request":
            continue
        fragment = event.get("body", b"")
        if len(body) + len(fragment) > MAX_BODY:
            raise OverflowError("Request exceeds allowed size")
        body.extend(fragment)
        if not event.get("more_body", False):
            break
    return bytes(body)


class FixedProxy:
    def __init__(self, *, guard_credential: bytes | None = None,
                 transport: httpx.AsyncBaseTransport | None = None):
        self._secret = guard_credential
        self._transport = transport

    async def _forward(self, scope, receive, send, *, guard: bool):
        if scope.get("type") != "http":
            return await respond(send, 404)
        if guard and scope.get("guard.oauth.authorized") is not True:
            return await respond(send, 401, b"Guard OAuth required")
        try:
            data = await _read_body(receive)
        except OverflowError:
            return await respond(send, 413)
        except ConnectionError:
            return await respond(send, 400)
        path = "/mcp" if guard and scope.get("path") == GUARD_ROUTE else scope.get("path", "/")
        if guard and path != "/mcp":
            return await respond(send, 404)
        url = (GUARD_ORIGIN if guard else LEGACY_ORIGIN) + path
        query = scope.get("query_string", b"")
        if query:
            url += "?" + query.decode("ascii", errors="strict")
        try:
            headers = _headers(scope, guard, self._secret)
            async with httpx.AsyncClient(
                transport=self._transport,
                timeout=httpx.Timeout(120.0, connect=5.0),
                trust_env=False, follow_redirects=False
            ) as client:
                async with client.stream(scope["method"], url,
                                         content=data, headers=headers) as response:
                    # Preserve OAuth redirects, challenges and cookies. Never
                    # reflect any forwarded identity or hop-by-hop response header.
                    prebuffered = response.is_stream_consumed
                    outbound = [(k.encode("ascii").lower(), v.encode("latin-1"))
                                for k, v in response.headers.multi_items()
                                if k.encode("ascii").lower() not in HOP
                                and k.encode("ascii").lower() not in FORWARDED
                                and (not prebuffered or k.lower() not in
                                     ("content-encoding", "content-length"))]
                    await send({"type": "http.response.start", "status": response.status_code,
                                "headers": outbound})
                    if prebuffered:
                        return await send({"type": "http.response.body",
                                           "body": response.content,
                                           "more_body": False})
                    async for chunk in response.aiter_raw():
                        await send({"type": "http.response.body", "body": chunk,
                                    "more_body": True})
                    return await send({"type": "http.response.body", "body": b"",
                                       "more_body": False})
        except (httpx.RequestError, RuntimeError, UnicodeError):
            return await respond(send, 503, b"Fixed upstream unavailable")

    async def guard_upstream(self, scope, receive, send):
        if scope.get("path") != GUARD_ROUTE:
            return await respond(send, 404)
        return await self._forward(scope, receive, send, guard=True)

    async def legacy_upstream(self, scope, receive, send):
        return await self._forward(scope, receive, send, guard=False)


def create_gateway(*, guard_oauth_factory: Callable[..., Any] | None = None,
                   guard_oauth_config: Any = None,
                   guard_credential: bytes | None = None,
                   transport: httpx.AsyncBaseTransport | None = None):
    """Create fixed-target router. F factory must wrap the exact Guard upstream.

    F contract:
        create_guard_oauth_app(*, guard_upstream, config) -> ASGIApp
    F must verify OAuth PKCE/owner consent/resource before invoking downstream,
    setting trusted ASGI scope["guard.oauth.authorized"] = True.
    Gateway never accepts client-supplied scope flags, OAuth approvals, target
    URLs or credentials. A absent/invalid F factory means Guard unavailable.
    """
    if guard_oauth_factory is not None:
        if not isinstance(guard_credential, bytes) or len(guard_credential) < 48:
            raise ValueError("Independent Guard internal credential required")
        if guard_oauth_config is None:
            raise ValueError("Guard OAuth config required")
    fixed = FixedProxy(guard_credential=guard_credential, transport=transport)
    guard_oauth_app = None
    if guard_oauth_factory is not None:
        # The only trusted callback is held by F's in-process OAuth gate.
        # F invokes it only after checking the access token, scope and resource.
        # The marker is never imported from HTTP headers or caller ASGI scope.
        async def authorized_guard_upstream(scope, receive, send):
            trusted = {**scope, "guard.oauth.authorized": True,
                       "path": GUARD_ROUTE}
            return await fixed.guard_upstream(trusted, receive, send)

        guard_oauth_app = guard_oauth_factory(
            guard_upstream=authorized_guard_upstream, config=guard_oauth_config
        )
        if not callable(guard_oauth_app):
            raise TypeError("F OAuth factory did not return ASGI app")

    async def app(scope, receive, send):
        if scope.get("type") == "lifespan":
            if guard_oauth_app is not None:
                return await guard_oauth_app(scope, receive, send)
            while True:
                event = await receive()
                if event["type"] == "lifespan.startup":
                    await send({"type": "lifespan.startup.complete"})
                elif event["type"] == "lifespan.shutdown":
                    await send({"type": "lifespan.shutdown.complete"})
                    return
        error = _validate_request(scope)
        if error is not None:
            return await respond(send, error)
        path = scope.get("path", "/")
        if is_guard_route(path):
            if guard_oauth_app is None:
                return await respond(send, 503, b"Guard OAuth not installed")
            if path == GUARD_ROUTE and not guard_credential:
                return await respond(send, 503, b"Guard credential unavailable")
            # No forwarded headers, proxy identity or client-controlled auth
            # verdict is passed to F. Its grant verifier uses installed state.
            clean = {**scope}
            clean.pop("guard.oauth.authorized", None)
            clean["headers"] = [(k, v) for k, v in scope.get("headers", ())
                                if k.lower() not in FORWARDED]
            # F exposes MCP as a Starlette Mount("/guard/mcp"), whose route
            # matches the slash-terminated internal form. Normalize ONLY
            # inside this trusted router, without client-visible redirects.
            if path == GUARD_ROUTE:
                clean["path"] = GUARD_ROUTE + "/"
                clean["raw_path"] = (GUARD_ROUTE + "/").encode("ascii")
            return await guard_oauth_app(clean, receive, send)
        return await fixed.legacy_upstream(scope, receive, send)
    return app


# No listener starts on import or through create_gateway.
# Only this explicit disabled-by-default installer entrypoint can bind 8896.
def installed_gateway_settings(environ=None):
    import json
    import os
    from pathlib import Path
    from .config import GuardConfig
    from .mcp_server import load_local_token
    from .oauth import GuardOAuthConfig, create_guard_oauth_app

    env = dict(os.environ if environ is None else environ)
    if env.get("MELLOW_GUARD_GATEWAY_ENABLED") != "1":
        raise ValueError("Guard gateway disabled; installer must explicitly enable")
    if env.get("MELLOW_GUARD_GATEWAY_BIND", "127.0.0.1") != "127.0.0.1":
        raise ValueError("Guard gateway must bind fixed loopback")
    if env.get("MELLOW_GUARD_GATEWAY_LISTEN_PORT", "8896") != "8896":
        raise ValueError("Guard gateway port must be fixed 8896")
    guard = GuardConfig.from_env(env)
    if (guard.bind, guard.port, guard.gateway_port, guard.hub_port) != (
        "127.0.0.1", 8898, 8897, 8876
    ):
        raise ValueError("Unexpected installed Guard/Hub port layout")
    home = Path(guard.home).resolve(strict=True)
    credential = load_local_token(guard.auth_file, home, guard.hub_source)
    state = Path(env.get("MELLOW_GUARD_GATEWAY_OAUTH_STATE_DB")
                 or home / "state" / "guard-oauth.sqlite")
    if not state.is_absolute() or state.is_symlink():
        raise ValueError("OAuth state path must be absolute non-symlink")
    state = state.resolve()
    if not state.is_relative_to(home) or state.is_relative_to(Path(guard.hub_source).resolve()):
        raise ValueError("OAuth state must be under independent Guard home")
    allowed_raw = env.get("MELLOW_GUARD_GATEWAY_REDIRECT_URIS")
    if not allowed_raw:
        raise ValueError("Missing exact installed OAuth redirect allowlist")
    redirects = json.loads(allowed_raw)
    if (not isinstance(redirects, list) or not redirects
            or any(not isinstance(x, str) or not x for x in redirects)
            or len(set(redirects)) != len(redirects)):
        raise ValueError("Invalid exact OAuth redirect list")
    oauth_config = GuardOAuthConfig(
        state_db=state, allowed_redirect_uris=tuple(redirects)
    )
    return {
        "guard_oauth_factory": create_guard_oauth_app,
        "guard_oauth_config": oauth_config,
        "guard_credential": credential,
    }


def main():
    import uvicorn
    settings = installed_gateway_settings()
    app = create_gateway(**settings)
    # Never trust tunnel-delivered forwarded headers as local ownership proof.
    # A owns process lifetime and SSH relay; C owns installation.
    uvicorn.run(app, host="127.0.0.1", port=8896,
                proxy_headers=False, forwarded_allow_ips="",
                access_log=False)


if __name__ == "__main__":
    main()
