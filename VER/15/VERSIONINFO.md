# Stage 15 — Global Authorization & Self-Development Architecture

Status: ACTIVE_VERIFIED / CUSTOMER_ACCEPTANCE_PENDING (control-plane deployment; independent Guard supervisor health not verified)
Release: 0.32.0rc43
Branch: feature/supervisor-v2
Date: 2026-12-09

## 2026-12-10 continuation checkpoint

2026-12-10 continuation: RC43 remains NOT_DEPLOYED; active runtime is RC42. Published baseline `bb661ff52a6c629c92e2d88cfbf7d6af1db85dda`. Isolated candidate `fe227ae0ac8c4c4a9e447729c61449ff` revision 2: 52/52 focused tests passed in 50.24 s, source integrity unchanged; `python -m compileall -q hub` exited 0. Exact evidence: `test-cab6bd050d1b4d1b9b5be925f8ecb0fc.json` and compile task `228cc80e1ec14a39be661a1f694d5668`. The repository-root continuity protocol matches the canonical SHA-256 `0b9bef1fbaa67b973d56c37164a2a53cdee84c21e3b28a8a6f46e0e2af8b3a15`; AGENTS references it. Final candidate revision 5: 52/52 passed in 57.60 s; no source changes; evidence test-28ecede6244c499d82bcf7d00f0266a2.json; semantic review approved source/docs only. The previous candidate/approval is historical, not authority for this new revision. Release staging returned INVALID_ARGUMENT; installed RC42 still classifies candidate_stage_release as protected. No staged release ID was observed. This worktree-based candidate contains documentation-only changes relative to its baseline, so control-plane prepare against it would not be a complete production update. Production-target control-plane package PREPARED / NOT_DEPLOYED: update `392ba94215ad40e9a5e1867f33d3e298`, candidate `d6b13f77595848709cb99758ca76db74` revision 2, source commit `8f9be2d4c849c40ff5d5df2d46f43dc303d2b93a`; four selected test files 29 passed in 20.58 s, evidence `test-3e782252de754e9dbe55b7892ed59c3c.json`, compileall exit 0. Full five-file worktree verification remains 52/52; changed existing Stage5 fixture was not re-certified against its older production baseline. Package path `E:\AI\control-plane-updates\392ba94215ad40e9a5e1867f33d3e298`; manifest SHA256 `c09d28ad5bc588d61ea4c15b5137445efa0bc5290920c1b1ac195530212f8916`; supervisor SHA256 `87f6f4830d21be3899a161f587911d949b36b7ebe5e5e080301f74b9ef3407fd`. Verified 16 payloads and 12 backups against unchanged production, no launch record, 2162647 bytes, no dependency environment replacement. Production-only service ownership fix and its local history retained. The separate patch-worker candidate_stage_release call remains blocked; the separate Guard connector status lookup for this control-plane ID returned INVALID_ARGUMENT, so independent Guard-journal registration/approval is not claimed. This receipt is a source-doc-only post-package record; the immutable payload is unchanged. Owner manual activation requires the existing authenticated owner/Guard admission checks and idle tasks; do not bypass any protected gate.; no activation, deployment, stop or restart is authorized in this session. CUSTOMER_ACCEPTANCE_PENDING.

## Objective

Use the existing protected OwnerBroker as the single policy authority. Separate
Owner, Development, Runtime, Automation and Identity, reuse valid policy without
repeated confirmations, and connect Simple Supervisor and maintenance without
introducing a parallel permission store.

## Implemented

- `hub/central_authorization.py`: closed authority/action registry and exact
  broker-bound decisions.
- Global and per-chat tier, TTL, revocation and audit remain in OwnerBroker.
- FULL is reusable; ASK remains exact one-use; SAFE remains read-only.
- Owner policy changes and OwnerBroker installation remain protected Owner
  operations.
- Release staging, activation and recovery are Development maintenance
  operations covered by a reusable valid policy after RC43 is active.
- Owner permission status exposes a read-only domain projection.
- SelfDevelop records an installed-broker Development decision while retaining
  the existing bounded review fallback when OwnerBroker is absent.
- Simple Supervisor connect and activate use Automation policy. Exact URL
  parsing, local browser observation, reviewer separation, target revalidation,
  durable open reservation and binding verification are unchanged.
- `user_confirmed` remains request intent and is never treated as owner
  identity or conversation identity.

## Identity boundary

Automation authorization does not prove identity. Binding succeeds only after
an exact saved conversation URL, trusted correspondence identity and the
existing browser target checks match. A valid authorization cannot substitute
for a missing or mismatched conversation identity.

## Verification

- Source commits: `274cfe9d36d4e80d3e986fd8b3437bc5e171e81d` and
  `6e06e068dd63923b1884729082a8dfb467d5b784`.
- Focused source verification: 46 passed in 44.92 seconds.
- Guard candidate `a2bb308cf3f34c5684205f87be8f1163`, revision 1,
  contains the complete RC43 source snapshot.
- Candidate verification: 46 passed in 46.85 seconds; syntax preflight and
  source-integrity checks passed.
- Candidate release admission requirements were inspected: current revision,
  verified test evidence, non-empty diff and complete release manifest are
  present.

## Deployment boundary

The installed runtime is still 0.32.0rc42. RC42 classifies
`candidate_stage_release` as a protected exact Owner operation, so the first
RC43 release staging is a one-time bootstrap that cannot consume the new
Development policy until RC43 itself is installed. No approval was fabricated
and no protected gate was bypassed.

Historical owner action (previous candidate only; do not use it for this new candidate): approve the pending `candidate_stage_release` request for
candidate `a2bb308cf3f34c5684205f87be8f1163`, revision 1, in the authenticated
OwnerBroker/MellowCodex owner UI. After staging, approve the returned release
activation if RC42 requests its separate protected approval. Then poll Guard to
`ACTIVE_VERIFIED` and confirm runtime `0.32.0rc43`.

## Stage 14 continuation

The existing Stage 14 supervisor
`e3e0e85f3d926d996e301620d3b21959` is preserved. Live end-to-end continuation
is not claimed while RC43 is not active; no replacement supervisor, random
conversation binding or browser message was created.

## Completion

Source implementation, integration and focused verification are complete.
Installation, installed-version readback and Stage 14 live end-to-end acceptance
remain blocked only by the authenticated owner bootstrap above. Therefore Stage
15 is not marked DEVELOPMENT_COMPLETE and customer acceptance is pending.

## 2026-12-10T01:21:15.6117866+02:00 - RC43 control-plane package prepared (not deployed)

Production-target control-plane package PREPARED / NOT_DEPLOYED: update `392ba94215ad40e9a5e1867f33d3e298`, candidate `d6b13f77595848709cb99758ca76db74` revision 2, source commit `8f9be2d4c849c40ff5d5df2d46f43dc303d2b93a`; four selected test files 29 passed in 20.58 s, evidence `test-3e782252de754e9dbe55b7892ed59c3c.json`, compileall exit 0. Full five-file worktree verification remains 52/52; changed existing Stage5 fixture was not re-certified against its older production baseline. Package path `E:\AI\control-plane-updates\392ba94215ad40e9a5e1867f33d3e298`; manifest SHA256 `c09d28ad5bc588d61ea4c15b5137445efa0bc5290920c1b1ac195530212f8916`; supervisor SHA256 `87f6f4830d21be3899a161f587911d949b36b7ebe5e5e080301f74b9ef3407fd`. Verified 16 payloads and 12 backups against unchanged production, no launch record, 2162647 bytes, no dependency environment replacement. Production-only service ownership fix and its local history retained. The separate patch-worker candidate_stage_release call remains blocked; the separate Guard connector status lookup for this control-plane ID returned INVALID_ARGUMENT, so independent Guard-journal registration/approval is not claimed. This receipt is a source-doc-only post-package record; the immutable payload is unchanged. Owner manual activation requires the existing authenticated owner/Guard admission checks and idle tasks; do not bypass any protected gate.

Historical next action: owner manual activation (completed on 2026-12-10). Customer acceptance remains pending.


## 2026-12-10T08:06:21.5211544+02:00 - RC43 deployed and verified

RC43 deployment verification (2026-12-10): owner explicitly requested activation of the existing update `392ba94215ad40e9a5e1867f33d3e298`. The initial MCP activation call returned INVALID_ARGUMENT, but durable readback showed STARTING with supervisor PID 7424; no activation retry was issued. Final update journal returned ACTIVE_VERIFIED and authenticated MCP reported runtime 0.32.0rc43. Post-deployment system health reported local and external connectors operational, Hub, MCP gateway, Guard, Guard gateway, OwnerBroker, Ollama, desktop and relay operational; no active tasks. The model was intentionally unloaded. Separate Guard status(service_id=hub) returned healthy=true, observed_healthy=true, supervisor_healthy=false, health_basis=verified_existing_services; the separate authenticated supervisor probe returned MCPError. No independent Guard supervisor admission/health claim is made. No rollback or additional restart was requested after successful activation. Customer live Stage 14 worker acceptance remains pending.
