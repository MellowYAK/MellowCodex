# Native SSH Manager & Secure Credential Vault

Status: RC5 Hub/MCP ACTIVE_VERIFIED; live external password authentication and remote command execution verified. Feature branch published; remaining live UI management acceptance pending. Historical checkpoints below describe earlier versions.
Baseline: RC49 runtime; canonical checkout HEAD 27d62fb9f79c948fd01407e6d35673e249d60122 contains unrelated uncommitted changes; pyproject reports RC47. Preserve those changes. No stage number assigned until canonical stage registry is reconciled.

## Scope and acceptance
Implement the approved SSHALLOW metadata store in the existing local AppData layout, local-only credential enrollment and host-key approval, Windows user-bound encrypted credential storage, persistent authenticated SSH sessions, remote command/status/cancellation and SFTP, localized desktop UI, MCP tools, task/supervisor evidence, installer dependencies, and release documentation. Enforce the existing OwnerBroker/Guard policy for each operation. No Codex CLI, plaintext credentials in MCP or log, blind host-key acceptance, or permission bypass.

Required live acceptance: local/manual and MCP enrollment, password/key authentication, wrong password and unauthorized/changed host rejection, execution and transfers, reconnect/concurrency/restart/revocation, no secret disclosure, supervisor integration, and a real MCP test against an independently owner-approved SSH test server. YakRelay is explicitly out of scope; it was only the incident that prompted the feature.

## Current security boundary
The SSH metadata layer is not an authorization authority. Local enrollment requires explicit local confirmation; SSH operations from MCP use the existing native task runner gate. There is no SSH-specific broker. An agent with arbitrary same-user shell execution can potentially invoke user-scope DPAPI or Credential Manager itself. DPAPI protects credentials at rest under the Windows account. It does not isolate them from arbitrary code executing with the same Windows user token. Do not represent encryption at rest as agent isolation. The initial key is discovered automatically and requires explicit local trust approval before authentication; independent verification is strongly recommended. Stored-key mismatches block authentication. A probe alone never grants trust.

## Checkpoint
2026-12-13: isolated candidate prepared from the current RC49 source, no live file or permission change. Existing central authorization registry has explicit runtime and development domains. Implement metadata and host fingerprint validation first; next integrate the owner-only credential boundary, SSH transport, task runner, MCP and localized UI. No release/version advancement until integrated source and required verification.

## 2026-12-13 development checkpoint
- Candidate revision 4: 24/24 focused tests passed, including Windows DPAPI API round-trip with synthetic input and fake SSH transports/SFTP channels. No live SSH authentication or MCP SSH execution has been proven.
- New code: hub/ssh_allow.py, hub/ssh_transport.py, hub/ssh_vault.py, hub/ssh_sessions.py; corresponding tests. General-purpose server IDs only; no YakRelay-specific integration.
- Pending: protected storage implementation in the existing owner boundary, local enrollment and revocation UI, localization, existing durable task/authorization integration, MCP registration, installation lock, real SSH end-to-end acceptance, release/build/Git. Source version mismatch and unrelated dirty source baseline must be reconciled before publishing.
- Existing candidate reader returned INVALID_ARGUMENT for hub/mcp_gateway.py and hub/app.py, even for small ranges; no policy change or alternate execution route used to defeat that restriction. Need supported indexed source/patch workflow.

## Integration worktree
Feature branch based on committed RC47; current installed RC49 has unrelated unpublished changes. Do not deploy this branch over RC49. No new broker; SSH admission follows existing native task gate. The local GUI and named MCP wrappers are now wired in source; installer lock, manual UI runtime and end-to-end tests remain pending.

Manual GUI actions now use the existing durable Hub task runner via a neutral SSH-Workspace and one persistent local chat. No second SSH runtime, broker, or task queue.

## 0.33.0rc1 ? verified development candidate
- Existing native tool runner and task admission are reused. SSH modules do not directly call OwnerBroker. Existing ordinary permission policy is unchanged.
- AppData: MellowCodex/SSH/SSHALLOW.json, known_hosts (public keys only), settings.json, vault/*.dpapi, logs/events.jsonl. Manual actions use the existing task service and a neutral SSH-Workspace.
- Tests: 31 passed, compileall exit 0, actual gateway catalog reports all 15 SSH tools. Real local SSH protocol was tested with synthetic password and RSA key; SFTP, pinned key mismatch, wrong password, reconnect, revoke, redaction. Qt enrollment is offscreen, not live owner UI acceptance.
- Dependency lock resolved with existing constraints: paramiko==5.1.0, bcrypt==5.1.0, invoke==3.0.3, pynacl==1.6.2. Test-only dependencies: E:/AI/artifacts/native-ssh-manager-test-deps. Live venv unchanged.
- Do not send passwords, private keys or passphrases to ChatGPT or MCP. Use native masked input. A confirmed fingerprint must be independently verified; a probe alone does not establish trust.
- DPAPI provides user-account encryption at rest. No guarantee against arbitrary same-user shell code; OS isolation is a distinct security boundary. Cancellation closes SSH channels but remote processes may already have acted.
- Feature branch based on committed RC47; installed RC49 has unpublished unrelated source changes. Do not replace the installed version with an older baseline. Full package, active integration and live MCP-to-approved-server acceptance not yet established.

## MCP interface
All native requests use chat_id and a stable request_id unless stated otherwise. Read task status and review actual receipts using existing task controls. Queued or a local confirmation request is not completed enrollment.

| Tool | Additional arguments / result |
|---|---|
| ssh_servers_list | saved metadata, including disabled drafts and encrypted credential presence (boolean only) |
| ssh_manager_open | local manager request |
| ssh_server_add | host, username, optional port/name; local confirmation |
| ssh_server_edit | server_id; action edit/change_password/change_key/enable/disable/revoke; optional non-secret edit fields; local confirmation |
| ssh_server_probe | server_id; observed host key without authentication or trust grant, including disabled drafts |
| ssh_server_remove | server_id; local confirmation |
| ssh_test_connection | server_id; temporary authentication |
| ssh_connect | server_id; chat-scoped session_id |
| ssh_disconnect | session_id |
| ssh_execute | session_id, command, timeout; durable task and output |
| ssh_execute_status | chat_id, task_id |
| ssh_upload | session_id, path, remote_path, timeout |
| ssh_download | session_id, path, remote_path, timeout; new workspace file |
| ssh_connections_list | current chat sessions |
| ssh_logs | filtered connection metadata |
| ssh_cancel | chat_id, task_id, expected_revision |

Example: request server enrollment for user@example.org, approve and enter credentials locally, list servers, connect by observed ID, then execute a read-only system inspection on the observed session. No relay-specific configuration.

## Dependency-aware update
Changed lockfiles are tested in a separate pinned environment. The existing owner-approved Guard handover remains required before activation; an unapproved request must not fence task admission. The running desktop needs a supported restart with the selected environment before using its native SSH manager.

### 0.33.0rc5 - Native SSH Manager: live MCP acceptance (2026-12-13)

- Native SSH server manager: add, list, select by saved ID/name, edit, remove, enable, disable and revoke; password/key replacement updates the locally stored credential, not the remote account password. Enrollment and credential changes require local owner confirmation.
- Windows DPAPI encryption at rest; credential presence is reported as a boolean. No secrets are exposed through MCP or logs. DPAPI is not isolation from arbitrary same-user code.
- Automatic first-use host-key discovery, explicit local trust approval, strict stored-key verification before authentication, and a read-only host-key probe even for disabled drafts.
- Persistent chat-scoped SSH sessions, connection testing, remote commands with stdout/stderr and exit code, disconnect, SFTP upload/download, status, cancellation and audit metadata. Existing native task admission remains in force; no SSH-specific broker or external SSH client is required.
- Local desktop UI: asynchronous key probe, operation receipts, credential presence hints and EN/HE/RU translations. Four missing pinned SSH packages were installed in the existing desktop Python environment; actual external host-key negotiation was verified there.
- Deployment: RC5 Hub/MCP ACTIVE_VERIFIED. Focused SSH suite: 43/43 passed; real loopback SSH password/key authentication and SFTP covered by development tests.
- Live acceptance on 2026-12-13: user-approved external server record enabled and pinned; an authenticated SSH session was established through MCP. Read-only `hostname` and `whoami` executed through that session, returned actual remote output and exit code 0, empty stderr, and recorded audit evidence. No remote files or configuration changed. This proves the deployed SSH command path and stored password authentication on the approved host.
- Remaining limitation: a live MCP `ssh_server_edit` request returned `native_ssh_manager_unavailable`, although a separate supported desktop IPC diagnostic returned a local confirmation request. Full chat-to-desktop management acceptance remains pending; external SFTP, cancellation and key authentication were not independently live-tested. No claim of universal production readiness.
- Publication: `feature/native-ssh-manager`; source implementation commit `3d59bd5308d3346a485f61b7aac5755a91c32d20`. No merge to main or new version number for this documentation-only update.
