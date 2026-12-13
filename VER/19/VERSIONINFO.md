# Stage 19 ? Native SSH Manager & Secure Credential Vault
- Status: SOURCE_VALIDATED / PRODUCTION_INTEGRATION_PENDING
- Development version: 0.33.0rc1. Source feature baseline: 4453a1c (RC47). Installed RC49 not changed.
- User scope: general SSH management, no relay dependency, no SSH-specific broker. Keep existing ordinary native task permissions.
- Task evidence: candidate 830a9cb896db4b0f9266955dbc83b75a (initial development); integrated Git worktree E:/AI/worktrees/native-ssh-manager.
- Actual verification: 31/31 Windows focused tests, real loopback SSH password/key/SFTP, offscreen Qt, compileall and actual MCP catalog 15 tools. Task c6b35832b22d4908ae75ff32399101a2 exit 0.
- Remaining: integrate exact feature diff into active RC49 without replacing unpublished unrelated changes; supported dependency-aware installer/build/deploy; live native UI and external ChatGPT MCP acceptance against an independently owner-approved SSH server.
- Security: DPAPI at rest under Windows user, not isolation from arbitrary same-user code.
- See docs/SSH_MANAGER.md for the actual tool contract and development history.

Live Hub/MCP deployment: `ACTIVE_VERIFIED` on 2026-12-13 after local owner approval. Integrated RC49 source hashes verified; dependency-aware testing and pre-admission owner check included. Desktop restart and external server acceptance remain pending.

### 0.33.0rc2 (2026-12-13)
- Save SSH server records before fingerprint approval, with encrypted credentials and connection disabled. First verified pin reuses the credential for the same account. 34 SSH tests passed; Hub/MCP activation ACTIVE_VERIFIED. Restart desktop to load updated UI.

### 0.33.0rc3 (2026-12-13)
- SSH Manager Test/Connect opens asynchronous host-key verification for disabled servers, never authenticates unapproved hosts, and reports actual operation receipts. Definitive SSH failures are closed without replay. 36 SSH tests passed, including real loopback protocol via UI and HTTP contract fixture. Hub/MCP ACTIVE_VERIFIED; desktop restart and external server approval remain required.

### 0.33.0rc4 (2026-12-13)
- First-use key discovery is automatic on enabling an SSH server; no manual fingerprint entry required. Explicit local consent is required before pinning, manual expected-pin mismatches block approval, and stored keys are checked before authentication. Refresh records before edit requests. 40 SSH tests passed; Hub/MCP ACTIVE_VERIFIED. Desktop restart and actual owner approval remain required for the relay.

### 0.33.0rc5 (2026-12-13)
- Chat-directed SSH management: edit metadata, replace stored password/key locally, enable/disable/revoke, probe saved hosts without authentication, and report encrypted credential presence. 43 SSH tests passed, Hub/MCP ACTIVE_VERIFIED. Repaired missing pinned Paramiko dependencies in legacy desktop environment and verified actual relay host-key negotiation. Desktop restart and owner host-key consent still required; external authentication not yet verified.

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
