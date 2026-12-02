# Domain migration status — 2026-12-02

## Goal and current status

Move the existing MellowCodex and MellowGuard MCP services from `agent.178-128-45-70.sslip.io` to the owned domain `server.mellowyak.com` using the existing DigitalOcean host, Nginx reverse proxy, and SSH reverse tunnel.

Both MellowCodex and MellowGuard are connected through ChatGPT on the new domain. A fresh health check on 2026-12-02 reported both external connectors operational, OAuth accepted_at_last_call, and external MCP round trips verified. The combined local status is unverified because the separate Guard authenticated supervisor probe returned ExceptionGroup (MCPError) and SSH-authentication evidence is stale; these diagnostics do not establish an outage.

## Verified host and DNS

- Host: DigitalOcean Droplet `dnd`, Ubuntu 24.04.5 LTS.
- Public IPv4: `178.128.45.70` (`eth0`). No active public IPv6 was found; no AAAA record is needed.
- `server.mellowyak.com` A record resolves to `178.128.45.70` from Windows and public resolvers 1.1.1.1 and 8.8.8.8. No AAAA answer was returned.
- The old `sslip.io` hostname currently resolves from the local network to Bezeq's block page.
- SSH and Nginx remain active. Nginx listens on ports 80 and 443.

## Public routes and tunnel

- MellowCodex: `https://server.mellowyak.com/mcp`.
- MellowGuard: https://server.mellowyak.com/guard/mcp (connected; fresh external MCP round trip verified).
- Existing reverse tunnel remains on remote loopback port 18897. Nginx forwards to `127.0.0.1:18897`, which is the existing local Guard gateway on Windows port 8896. That gateway hosts both `/mcp` and `/guard/mcp` routes. Ember ports 18765 and 18893 were left unchanged.
- The existing reverse tunnel and Nginx routing remain in use; the public ChatGPT connection uses server.mellowyak.com. No parallel service or tunnel was created.

## Files changed and backups

- Server: `/etc/nginx/sites-available/server-mellowyak` (new HTTPS vhost); symlink `/etc/nginx/sites-enabled/server-mellowyak`.
- Server certificate: `/etc/letsencrypt/live/server-mellowyak/`; renewal configuration `/etc/letsencrypt/renewal/server-mellowyak.conf`.
- Server backups: `/root/backups/domain-migration-20261202/local-agent` and `/root/backups/domain-migration-20261202/server-mellowyak-pre-hostfix`.
- Windows: `E:\AI\state\relay.json`, `public_url` updated to `https://server.mellowyak.com`; existing `enabled=false`, relay host and port retained. Backup: `E:\AI\state\relay.json.domain-migration-20261202.bak`.
- Windows deployment record: `E:\AI\state\mcp\deployment.json`, domain set to `server.mellowyak.com`. Backup: `E:\AI\state\mcp\deployment.json.domain-migration-20261202.bak`.

## TLS renewal

The certificate was issued by the existing `/opt/ember-certbot/bin/certbot` using the existing webroot `/var/lib/letsencrypt`. It expires 2027-03-02. The existing `ember-cert-renew.timer` invokes the same Certbot installation every six hours and reloads Nginx after renewal.

## Checks actually performed

- Fresh shared health check: MellowCodex and MellowGuard both reported operational, OAuth accepted at last call, and external round trips verified.
- Network/DNS inspection completed; forwarded HTTP returned 200 and SSH endpoint was reachable. The SSH-authentication evidence itself is stale and should not be confused with reachability.
- Local Hub, MCP gateway, Guard, Guard gateway, Ollama and OwnerBroker were reported operational. The model was unloaded intentionally.
- The aggregate local status is unverified: the independent Guard authenticated supervisor probe returned ExceptionGroup (MCPError). This is a probe failure, not proof of a service outage.
- The user confirmed the new Guard connection in ChatGPT; MellowCodex is also connected. These are the current connection results, superseding the earlier setup rejection evidence.
## Current diagnostic limits

The current external MCP success is independently evidenced for both connectors. The remaining unverified items are the local Guard supervisor's authenticated status call (ExceptionGroup (MCPError)) and stale SSH-authentication evidence. Network reachability, HTTP forwarding and the actual external MCP round trips succeeded. Do not reinterpret the local probe error as an outage.

## Historical setup failures (superseded)

The OAuth discovery/issuer mismatch and ChatGPT rejection described in the historical sections below occurred before the user completed reconnection. They are retained as history only; they are not the current connection state.
## Recovery

- Nginx rollback for the new domain: remove the `server-mellowyak` symlink and reload Nginx; the original `local-agent` site backup remains at the path above.
- Windows URL rollback: restore the `relay.json` backup and restart the existing MCP services through the normal reconciler.
- Do not remove old vhost/certificate settings until both new OAuth flows have been verified.
## Historical 2026-12-02 follow-up — task recovery and pre-reconnection status (superseded)

The MellowCodex task-recovery fix is merged into the local source as candidate version 0.27.1. The five required test files passed (26 tests); source version metadata is 0.27.1, but the live Hub remains 0.27.0 pending the Guard-mediated release workflow. A fresh request to https://server.mellowyak.com/guard/.well-known/oauth-authorization-server still returned issuer https://agent.178-128-45-70.sslip.io/guard. Every installed Guard release inspected continues to hardcode the old OAuth base; no supported runtime configuration was found. That was the pre-reconnection state. Current status is recorded at the top of this document; both external MCP connectors were subsequently verified operational on the new domain.

## Historical ChatGPT plugin rejection evidence — 2026-12-02 (superseded)

The attempted server URL https://server.mellowyak.com/guard/mcp returns HTTP 401 with WWW-Authenticate: Bearer resource_metadata=https://agent.178-128-45-70.sslip.io/.well-known/oauth-protected-resource/guard/mcp. The new-domain authorization-server discovery endpoint also returns issuer and authorize/token/register endpoints on the old hostname. This mismatch explains why ChatGPT rejected the new URL during plugin setup: discovery leaves the new domain and points the client to the blocked old hostname. This records the earlier rejection only. It was superseded after the user's successful ChatGPT reconnection and fresh verified MCP round trip.