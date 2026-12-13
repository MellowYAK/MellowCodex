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
