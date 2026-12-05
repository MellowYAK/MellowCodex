"""Guard-only OAuth 2.1 provider. SDK 2.3.0; no Hub imports or credentials."""
import hashlib
import html
import argparse
import sys
import json
import re
import secrets
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from mcp.server.auth.provider import (
    AccessToken, AuthorizationCode, RefreshToken, TokenError, AuthorizeError,
    RegistrationError, construct_redirect_uri,
)
from mcp.server.auth.routes import create_auth_routes
from mcp.server.auth.settings import ClientRegistrationOptions
from mcp.shared.auth import OAuthClientInformationFull, OAuthToken
from pydantic import AnyHttpUrl
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse
from starlette.routing import Route, Mount
from starlette.types import ASGIApp

BASE = "https://server.mellowyak.com"
ISSUER = BASE + "/guard"
RESOURCE = ISSUER + "/mcp"
SCOPE = "guard:repair"
AUTH_WELL_KNOWN = "/.well-known/oauth-authorization-server/guard"
RESOURCE_WELL_KNOWN = "/.well-known/oauth-protected-resource/guard/mcp"
CHALLENGE = re.compile(r"[A-Za-z0-9_-]{43}\Z")
CHATGPT_DCR_REDIRECT = re.compile(r"https://chatgpt\.com/connector/oauth/[A-Za-z0-9_-]{8,128}\Z")


def _registration_redirect_allowed(uri, exact_allowlist):
    """Permit exact callbacks, plus ChatGPT's documented callback-ID DCR URI."""
    return uri in exact_allowlist or bool(CHATGPT_DCR_REDIRECT.fullmatch(uri))


@dataclass(frozen=True)
class GuardOAuthConfig:
    state_db: Path
    allowed_redirect_uris: tuple[str, ...]
    access_ttl: int = 900
    refresh_ttl: int = 2592000

    def __post_init__(self):
        if not self.allowed_redirect_uris:
            raise ValueError("Exact approved redirect allowlist required")
        if self.state_db.name in ("oauth.sqlite", "hub.sqlite"):
            raise ValueError("Guard needs a separate SQLite store")
        for uri in self.allowed_redirect_uris:
            p = urlsplit(uri)
            if (p.scheme != "https" or p.hostname not in ("chatgpt.com", "chat.openai.com")
                    or p.port not in (None, 443) or p.username or p.password or p.fragment or p.query):
                raise ValueError("Invalid exact ChatGPT callback")


def hashed(value):
    return hashlib.sha256(value.encode()).hexdigest()


class _DatabaseTransaction:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path, timeout=15)
        self.db.execute("CREATE TABLE IF NOT EXISTS guard_oauth(kind TEXT,id TEXT,data TEXT,expires REAL,PRIMARY KEY(kind,id))")
        return self.db

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type is None:
                self.db.commit()
            else:
                self.db.rollback()
        finally:
            self.db.close()
        return False


class GuardOAuthProvider:
    def __init__(self, config):
        self.config = config

    def database(self):
        return _DatabaseTransaction(self.config.state_db)

    def read(self, db, kind, key):
        row = db.execute("SELECT data FROM guard_oauth WHERE kind=? AND id=? AND expires>?",
                         (kind, key, time.time())).fetchone()
        return json.loads(row[0]) if row else None

    def write(self, db, kind, key, data, ttl):
        db.execute("INSERT INTO guard_oauth VALUES(?,?,?,?)",
                   (kind, key, json.dumps(data), time.time() + ttl))

    def consume(self, db, kind, key):
        data = self.read(db, kind, key)
        if data is None:
            raise TokenError(error="invalid_grant")
        db.execute("DELETE FROM guard_oauth WHERE kind=? AND id=?", (kind, key))
        return data

    async def get_client(self, client_id):
        with self.database() as db:
            item = self.read(db, "client", client_id)
        return OAuthClientInformationFull(**item) if item else None

    async def register_client(self, client):
        redirects = tuple(str(u) for u in client.redirect_uris or [])
        if not redirects or any(not _registration_redirect_allowed(x, self.config.allowed_redirect_uris) for x in redirects):
            raise RegistrationError(error="invalid_redirect_uri")
        if client.token_endpoint_auth_method not in (None, "none"):
            raise RegistrationError(error="invalid_client_metadata")
        if client.scope not in (None, SCOPE):
            raise RegistrationError(error="invalid_client_metadata")
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT COUNT(*) FROM guard_oauth WHERE kind='client' AND expires>?",
                          (time.time(),)).fetchone()[0] >= 32:
                raise RegistrationError(error="invalid_client_metadata")
            db.execute("DELETE FROM guard_oauth WHERE kind='client' AND id=?", (client.client_id,))
            self.write(db, "client", client.client_id, client.model_dump(mode="json"), 2592000)

    async def authorize(self, client, params):
        if params.resource != RESOURCE:
            raise AuthorizeError(error="invalid_target")
        if params.scopes != [SCOPE]:
            raise AuthorizeError(error="invalid_scope")
        if (str(params.redirect_uri) not in self.config.allowed_redirect_uris
                or not CHALLENGE.fullmatch(params.code_challenge)):
            raise AuthorizeError(error="invalid_request")
        ticket = secrets.token_urlsafe(32)
        request_id = secrets.token_urlsafe(18)
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            self.write(db, "pending", hashed(ticket),
                       {"request_id": request_id, "client_id": client.client_id,
                        "redirect_uri": str(params.redirect_uri), "resource": RESOURCE,
                        "scopes": [SCOPE], "code_challenge": params.code_challenge,
                        "state": params.state,
                        "redirect_uri_provided_explicitly": params.redirect_uri_provided_explicitly}, 300)
        return ISSUER + "/consent?ticket=" + ticket

    def pending(self, ticket):
        with self.database() as db:
            value = self.read(db, "pending", hashed(ticket))
        return {key: value[key] for key in ("request_id", "client_id", "redirect_uri",
                                              "resource", "scopes")} if value else None

    @staticmethod
    def _binding(data):
        """Hash the entire exact pending grant including PKCE and state."""
        return hashed(json.dumps(data, sort_keys=True, separators=(",", ":")))

    def record_local_owner_decision(self, ticket, request_id, allow):
        """LOCAL TRUSTED PROCESS ONLY. Never expose this method on any network route.

        The Windows account able to execute this code and write the private Guard
        SQLite file is the authority. This is NOT an OS sandbox or proof of a
        physically present user. The shipped CLI additionally requires a TTY
        and typed confirmation.
        """
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            data = self.read(db, "pending", hashed(ticket))
            if not data or data["request_id"] != request_id:
                raise ValueError("No matching unexpired request")
            if self.read(db, "decision", hashed(ticket)):
                raise ValueError("Decision already recorded")
            self.write(db, "decision", hashed(ticket),
                       {"request_id": request_id, "binding": self._binding(data),
                        "allow": bool(allow)}, 120)

    def find_pending_by_request_id(self, request_id):
        """Local CLI lookup only; request ID is public but cannot grant via HTTP."""
        with self.database() as db:
            rows = db.execute(
                "SELECT id,data FROM guard_oauth WHERE kind='pending' AND expires>?",
                (time.time(),)).fetchall()
        matches = [(key, json.loads(data)) for key, data in rows
                   if json.loads(data).get("request_id") == request_id]
        if len(matches) != 1:
            raise ValueError("Unknown or ambiguous unexpired pending request")
        return matches[0]

    def record_local_by_request_id(self, request_id, allow):
        """Local operator CLI only: no ticket enters the process argument list."""
        key, data = self.find_pending_by_request_id(request_id)
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            current = self.read(db, "pending", key)
            if not current or current != data or self.read(db, "decision", key):
                raise ValueError("Expired, changed, or previously decided request")
            self.write(db, "decision", key, {
                "request_id": request_id, "binding": self._binding(current),
                "allow": bool(allow)}, 120)

    def consume_local_decision(self, ticket, request_id):
        """HTTP can only CONSUME a prior SQLite decision, never grant one."""
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            data = self.read(db, "pending", hashed(ticket))
            decision = self.read(db, "decision", hashed(ticket))
            if (not data or not decision or data["request_id"] != request_id or
                    decision["request_id"] != request_id or
                    decision["binding"] != self._binding(data)):
                raise TokenError(error="invalid_grant")
            self.consume(db, "decision", hashed(ticket))
            data = self.consume(db, "pending", hashed(ticket))
            if not decision["allow"]:
                return construct_redirect_uri(data["redirect_uri"], error="access_denied", state=data["state"])
            code, sub = secrets.token_urlsafe(36), secrets.token_hex(16)
            self.write(db, "grant", sub, {"client_id": data["client_id"]}, self.config.refresh_ttl)
            self.write(db, "code", hashed(code), {
                "client_id": data["client_id"], "scopes": [SCOPE], "resource": RESOURCE,
                "subject": sub, "expires_at": time.time() + 120,
                "code_challenge": data["code_challenge"], "redirect_uri": data["redirect_uri"],
                "redirect_uri_provided_explicitly": data["redirect_uri_provided_explicitly"]}, 120)
            return construct_redirect_uri(data["redirect_uri"], code=code, state=data["state"])

    async def load_authorization_code(self, client, code):
        with self.database() as db:
            data = self.read(db, "code", hashed(code))
        return AuthorizationCode(code=code, **data) if data and data["client_id"] == client.client_id else None

    def issue(self, db, client, subject):
        grant = self.read(db, "grant", subject)
        if not grant or grant["client_id"] != client:
            raise TokenError(error="invalid_grant")
        access, refresh = secrets.token_urlsafe(40), secrets.token_urlsafe(40)
        now = int(time.time())
        core = {"client_id": client, "subject": subject, "scopes": [SCOPE], "resource": RESOURCE}
        self.write(db, "access", hashed(access),
                   {**core, "expires_at": now + self.config.access_ttl}, self.config.access_ttl)
        self.write(db, "refresh", hashed(refresh),
                   {**core, "expires_at": now + self.config.refresh_ttl}, self.config.refresh_ttl)
        return OAuthToken(access_token=access, refresh_token=refresh, expires_in=self.config.access_ttl, scope=SCOPE)

    async def exchange_authorization_code(self, client, code):
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            data = self.consume(db, "code", hashed(code.code))
            if data["client_id"] != client.client_id or data["resource"] != RESOURCE:
                raise TokenError(error="invalid_grant")
            return self.issue(db, client.client_id, data["subject"])

    async def load_refresh_token(self, client, refresh):
        with self.database() as db:
            data = self.read(db, "refresh", hashed(refresh))
        return RefreshToken(token=refresh, **data) if data and data["client_id"] == client.client_id and data["resource"] == RESOURCE else None

    async def exchange_refresh_token(self, client, token, scopes):
        if scopes != [SCOPE]:
            raise TokenError(error="invalid_scope")
        with self.database() as db:
            db.execute("BEGIN IMMEDIATE")
            data = self.consume(db, "refresh", hashed(token.token))
            if data["client_id"] != client.client_id or data["resource"] != RESOURCE:
                raise TokenError(error="invalid_grant")
            return self.issue(db, client.client_id, data["subject"])

    async def load_access_token(self, token):
        with self.database() as db:
            data = self.read(db, "access", hashed(token))
            if data and (data["resource"] != RESOURCE or data["scopes"] != [SCOPE]
                         or not self.read(db, "grant", data["subject"])):
                data = None
        return AccessToken(token=token, client_id=data["client_id"], scopes=data["scopes"],
                           resource=data["resource"], expires_at=data["expires_at"]) if data else None

    async def revoke_token(self, token):
        subject = getattr(token, "subject", None)
        if not subject:
            with self.database() as db:
                raw = getattr(token, "token", "")
                data = self.read(db, "access", hashed(raw)) or self.read(db, "refresh", hashed(raw))
                subject = data.get("subject") if data else None
        if subject:
            with self.database() as db:
                db.execute("DELETE FROM guard_oauth WHERE kind='grant' AND id=?", (subject,))


class GuardBearerGate:
    def __init__(self, upstream, provider):
        self.upstream, self.provider = upstream, provider

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await PlainTextResponse("Forbidden", status_code=403)(scope, receive, send)
        headers = scope.get("headers", [])
        bearer = [v.decode("latin1") for k, v in headers if k.lower() == b"authorization"]
        token = bearer[0][7:] if len(bearer) == 1 and bearer[0].startswith("Bearer ") else None
        access = await self.provider.load_access_token(token) if token else None
        if not access or access.resource != RESOURCE or SCOPE not in access.scopes:
            return await PlainTextResponse("Unauthorized", status_code=401, headers={
                "WWW-Authenticate": 'Bearer resource_metadata="' + BASE + RESOURCE_WELL_KNOWN + '"',
                "Cache-Control": "no-store"})(scope, receive, send)
        clean = dict(scope)
        clean["headers"] = [(k, v) for k, v in headers if k.lower() not in {
            b"authorization", b"proxy-authorization", b"forwarded", b"x-forwarded-for",
            b"x-forwarded-host", b"x-forwarded-proto", b"x-real-ip"}]
        return await self.upstream(clean, receive, send)


def create_guard_oauth_app(*, guard_upstream: ASGIApp, config: GuardOAuthConfig) -> ASGIApp:
    provider = GuardOAuthProvider(config)

    async def consent_get(req):
        ticket = req.query_params.get("ticket", "")
        data = provider.pending(ticket)
        if not data:
            return PlainTextResponse("Request expired or invalid. Return to ChatGPT and reconnect.", status_code=400)
        if "text/html" not in req.headers.get("accept", ""):
            return JSONResponse(data, headers={"Cache-Control": "no-store"})
        request_id = html.escape(data["request_id"], quote=True)
        safe_ticket = html.escape(ticket, quote=True)
        details = html.escape(json.dumps(data, indent=2))
        approve_uri = "mellowguard://approve/" + request_id
        page = (
            '<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Mellow Guard connection</title><body><main>'
            '<h1>Connect ChatGPT to Mellow Guard</h1>'
            '<p>Approve on this Windows computer. No terminal or commands are needed.</p>'
            '<p><a href="' + approve_uri + '">1. Open Windows approval</a></p>'
            '<p>If your browser asks, allow it to open Mellow Guard. Review the request and choose Yes in the Windows dialog.</p>'
            '<details><summary>Connection details</summary><pre>' + details + '</pre></details>'
            '<form method="post" action="/guard/consent">'
            '<input type="hidden" name="ticket" value="' + safe_ticket + '">'
            '<input type="hidden" name="request_id" value="' + request_id + '">'
            '<button type="submit">2. Finish connection</button></form>'
            '<p>Only approve a connection you started. If it expires, return to ChatGPT and connect again.</p>'
            '</main></body></html>'
        )
        return HTMLResponse(page, headers={
            "Cache-Control": "no-store", "Referrer-Policy": "no-referrer",
            "Content-Security-Policy": "default-src 'none'; form-action 'self' " + " ".join(config.allowed_redirect_uris) + "; frame-ancestors 'none'; base-uri 'none'",
        })

    async def consent_post(req):
        # No owner credential, header, loopback identity or approval flag is
        # ever accepted from HTTP. A separate local CLI must have committed
        # the exact binding to Guard SQLite before this request can succeed.
        form = await req.form()
        try:
            url = provider.consume_local_decision(str(form.get("ticket", "")),
                                                  str(form.get("request_id", "")))
        except TokenError:
            return PlainTextResponse("Local approval missing or invalid", status_code=403)
        return RedirectResponse(url, status_code=303, headers={"Cache-Control": "no-store"})

    async def authorization_metadata(req):
        return JSONResponse({"issuer": ISSUER, "authorization_endpoint": ISSUER + "/authorize",
            "token_endpoint": ISSUER + "/token", "registration_endpoint": ISSUER + "/register",
            "response_types_supported": ["code"], "grant_types_supported": ["authorization_code", "refresh_token"],
            "token_endpoint_auth_methods_supported": ["none"], "code_challenge_methods_supported": ["S256"],
            "scopes_supported": [SCOPE]})

    async def resource_metadata(req):
        return JSONResponse({"resource": RESOURCE, "authorization_servers": [ISSUER], "scopes_supported": [SCOPE]})

    return Starlette(routes=[
        Route(AUTH_WELL_KNOWN, authorization_metadata, methods=["GET"]),
        Route(RESOURCE_WELL_KNOWN, resource_metadata, methods=["GET"]),
        Route("/guard/consent", consent_get, methods=["GET"]),
        Route("/guard/consent", consent_post, methods=["POST"]),
        Mount("/guard/mcp", app=GuardBearerGate(guard_upstream, provider)),
        Mount("/guard", routes=create_auth_routes(
            provider=provider, issuer_url=AnyHttpUrl(ISSUER),
            client_registration_options=ClientRegistrationOptions(enabled=True, valid_scopes=[SCOPE], default_scopes=[SCOPE]))),
    ])


def owner_consent_cli(argv=None):
    """Run ONLY as local OS-account interactive command, never from HTTP.

    python oauth.py owner-decision --state-db GUARD_PRIVATE_SQLITE
                    --request-id DISPLAYED_ID

    The CLI reads the installed exact pending request and displays its
    client_id, redirect_uri, resource and scopes. Requiring a terminal
    prevents noninteractive shell invocations. It is NOT a defense against
    a malicious process already running under the same Windows user.
    """
    parser = argparse.ArgumentParser(description="Local Mellow Guard owner approval")
    parser.add_argument("action", choices=["owner-decision"])
    parser.add_argument("--state-db", type=Path, required=True)
    parser.add_argument("--request-id", required=True)
    args = parser.parse_args(argv)
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        raise SystemExit("Interactive local terminal required")
    # The CLI does not invoke the web factory: redirect configuration is
    # enforced at client registration and authorization time.
    class _Local:
        state_db = args.state_db
    provider = GuardOAuthProvider(_Local())
    try:
        _, data = provider.find_pending_by_request_id(args.request_id)
    except ValueError as exc:
        raise SystemExit(str(exc))
    data = {key: data[key] for key in ("request_id", "client_id",
                                       "redirect_uri", "resource", "scopes")}
    print(json.dumps(data, indent=2))
    print("This authorizes Guard repair access to the displayed client.")
    typed = input("Type APPROVE " + args.request_id + " to approve, or DENY " +
                  args.request_id + " to deny: ")
    if typed == "APPROVE " + args.request_id:
        allow = True
    elif typed == "DENY " + args.request_id:
        allow = False
    else:
        raise SystemExit("No decision recorded")
    provider.record_local_by_request_id(args.request_id, allow)
    print("Decision recorded locally; return to ChatGPT to finish consent.")


if __name__ == "__main__":
    owner_consent_cli()
