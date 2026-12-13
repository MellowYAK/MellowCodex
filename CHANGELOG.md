## 0.32.0rc47 - Stage 18 locator diagnostic (2026-12-10)

## 0.33.0rc1 ? 2026-12-13 ? Native SSH Manager (development candidate)
- Add SSHALLOW, pinned server fingerprints, local-only password/key enrollment and user-scope DPAPI.
- Add persistent SSH sessions, remote commands, SFTP transfers, cancellation, filtered logs and 15 native MCP tools using the existing task runner.
- Add Qt SSH Manager with English, Hebrew and Russian catalogs; lock Paramiko and required dependencies.
- Validation: 31 focused tests passed on Windows, real loopback SSH password/key/SFTP, offscreen Qt and actual MCP tool catalog. Production RC49 remains unchanged. Git feature baseline RC47; integration into RC49 and deployment pending.
- Security boundary: DPAPI does not isolate secrets from arbitrary code running as the same Windows user. No SSH-specific broker is introduced.

RC47 adds the experimental read-only MCP tool `mcp_conversation_locator_test`, backed by `hub/mcp_locator.py` and the existing authenticated Hub gateway. Mirror the actual user request without a URL, then use normal MCP native ChatGPT window inventory, distinctive exact-message history search, and opened-chat inspection. Review all three evidence tasks and call the diagnostic with their actual IDs and mirrored search/content markers. It accepts only the current authenticated session's own reviewed tasks within one hour, same native window, exact unique search result and opened content, and a unique exact-title entry in the fixed read-only local ChatGPT desktop catalog. It returns a derived direct URL candidate and, when an existing route prefix is unambiguous, a derived project URL. Missing/ambiguous/foreign/stale evidence, catalog mismatch and existing locator collisions fail closed. No automatic URL binding, authorization grant, browser, Codex CLI/model, credential file, remote conversation API, or direct computer action by this diagnostic. Title-based catalog correspondence is not direct canonical URL observation. A synced native ChatGPT app and local catalog are prerequisites; the calling model orchestrates the already available MCP actions. Source validation: 12 focused tests passed in 7.17s (new locator tests plus existing session correlation and identity probe). Actual read-only feature-source repeat against live same-chat records and fresh opened native transcript returned the same unique ID and derived URL as the sandbox, without providing current provider ID or URL (task e6f0e0dd5bed40fb90bcc67c6d9a845a). An attempted repeat search click was rejected because its observation expired; cancelled without effect. The previously reviewed exact search was reused with fresh opened content. The first shell test mangled Hebrew in stdin; ASCII Unicode escapes corrected the test input, with no weakening of the resolver. RC46 remains active at source publication; isolated production-target candidate and supported activation pending. Independent new-chat acceptance, link opening and direct observation of canonical URL are pending. No new dependencies or private IDs/text in Git. See VER/18/VERSIONINFO.md.

## 0.32.0rc46 - Stage 18 session correlation (2026-12-10)

RC46 Stage 18 ACTIVE_VERIFIED (2026-12-10T11:52:43.918593+02:00): source commit 1ddcad57de8aa41d226cbcd6509dfe5f4c960d60; candidate 9425d4693d14456ba1929dbcab94f648 revision 3; exact candidate tests 48 passed in 43.13 s, source_changed empty, evidence test-133b46f58f9149ea95b27a9f0418a3a2.json. Update 15f1499f8f6f4650846357f657e2c2ff; activation submitted once, MCP response disconnected with INVALID_ARGUMENT; durable journal subsequently STARTING and ACTIVE_VERIFIED. All 11 deployed payloads and previous-file backups verified against manifest, source matches deployed payloads after newline normalization, installed RC46 confirmed. Manifest SHA256 f345c37728785cd40a2ccdbe8859da48f6198ffc668c58ebaa3080c825934b56. Two genuine authenticated mobile calls after activation returned metadata_received=true, bound=true, current_request_matched=true, same existing local chat. First used the existing conversation key; second omitted conversation_key, local_chat_id and conversation_url. No duplicate chat was created in this flow. No browser. Existing Simple Supervisor lifecycle done, enabled=false, two verified deliverables, goal_verified=true, local_readback_proof=true, four of four reported evidence IDs associated and zero unmatched after later unrelated tasks. Session status worker_mcp_session_correlated=true, worker_received_url=null, worker_received_url_verified=false. URL-specific connection_state remains connection_required and identity_exchange worker_url_required; these do not prevent local completion. Automatic status/continuation false, authorization_granted=false. All listed local services and external connectors reported operational; no active tasks at post-install check. Same-session mobile correlation and historical evidence fix are development-complete and live-verified. Canonical private URL retrieval and cross-device session stability remain unverified and cannot be inferred; official OpenAI documentation defines an opaque correlation identifier, not a URL. No shared link created, no authority changes, no raw private identifiers published. The two pre-existing stale legacy feedback-binding test fixtures were not re-certified in the selected suite. Customer acceptance remains pending. This source receipt updates continuity after deployment; immutable package and its preactivation checkpoint are retained unchanged. No additional version, browser operation or new deployment is required for this diagnostic scope.

Stage 18 RC46: The authenticated MCP gateway derives a scoped SHA-256 correlation from the verified connector grant and inbound OpenAI subject/session. Existing chat database stores only the scoped digest and chat reference. The same session can recover its existing local chat without a model-supplied conversation key; conflicting chat, project, session and URL associations are rejected. Legacy callers without metadata retain their existing key workflow. Private conversation URLs remain separate and use existing locator validation; no URL is generated from a digest, no sharing or authorization is granted. Simple Supervisor projects MCP correlation separately from URL verification. Explicit reported action IDs are resolved within the same local chat and objective/report timestamps, so historical verified evidence remains visible after unrelated work. Existing local and browser completion gates remain unchanged. Source validation: 9 focused tests passed in 6.45 s, including four Stage 18 tests and previous Stage 16/17 tests. Prior Stage 17 identified two stale legacy test fixtures; no broader suite claim. RC45 active at source-validation time, RC46 package and live correlation not yet verified. Mobile/web equivalence and direct private URL retrieval remain unverified.

Stage checkpoint: VER/18/VERSIONINFO.md.

## 0.32.0rc45 - Stage 17 identity probe (2026-12-10)

RC45 Stage 17 identity probe (2026-12-10): active update 8609d57b496f4ede90f44c1efe675b52, candidate ee258a7ea0b04262bc29ebec4cfd5ada revision 2. Adds read-only mcp_identity_probe and opt-in mcp-identity-probe: message_id prefix on sync_conversation_message for clients with cached tool catalogs. Reads only allowlisted inbound Context metadata, returns field presence and truncated SHA-256 session fingerprint; no raw values, credentials, identity binding or permission changes. Focused tests 3/3 passed in 3.46s, exact candidate unchanged. Earlier run exposed an incorrect test assumption about SDK RequestParamsMeta (fixed in the new test), and two failures in unchanged test_mcp_feedback_binding fixtures lacking bridge.supervisor; broader regression suite is not claimed passed. Activation submitted once; transient MCP INVALID_ARGUMENT during service transition; durable status ACTIVE_VERIFIED. First live diagnostic attempt had obsolete project ID after project rebind, returned an error and was not recorded; corrected same request ID returned a single successful real mobile probe from request_context.meta. openai/session and openai/subject present; allowlisted conversation-ID, project-ID and URL fields absent; actual conversation_url null. Session fingerprint is not a canonical ChatGPT ID. No browser, no identity binding, no raw values returned; no fingerprint or private identity stored in source documentation. New standalone tool is implemented, but current connector catalog remained cached; successful live call used explicit existing sync fallback. No second successful probe; session stability across calls or clients, URL mapping, and supervisor lifecycle completion remain unverified/outside this narrow diagnostic scope.

Stage checkpoint: VER/17/VERSIONINFO.md.

## 0.32.0rc44 - Stage 16 evidence repair (2026-12-10)

RC44 deployment ACTIVE_VERIFIED (2026-12-10T10:18:20.184466+02:00): Owner explicitly requested installation of existing update 9dbb18a3ac1d4bd080f5de4c2ccc6fca (request rc44-owner-manual-install-01, recover false). Activation submitted once; MCP returned INVALID_ARGUMENT during service transition, then durable readback confirmed ACTIVE_VERIFIED. Authenticated MCP reports runtime 0.32.0rc44. Post-deployment health reports all listed local services and external connectors operational, no active tasks. Independent Guard status reports healthy and observed_healthy true, supervisor_healthy false; the separate authenticated Guard supervisor probe remains unavailable. No independent supervisor health claim is made. No new package or activation retry. Live feature/customer acceptance pending; 41 candidate tests are prior development evidence, not live feature validation.

RC44 package PREPARED / NOT_DEPLOYED: update 9dbb18a3ac1d4bd080f5de4c2ccc6fca; candidate c6f290feaaab4a048018ff0f4d9d387a revision 2; 41 tests passed in 40.36 s on the exact installation candidate, no candidate source changes during tests. Existing acceptance suite restored byte-for-byte and additive Stage 16 tests moved into tests/test_supervisor_stage16.py. Package path E:\AI\control-plane-updates\9dbb18a3ac1d4bd080f5de4c2ccc6fca; manifest SHA256 f209c4c8f1c0901c5cde42ff95a01439023cfa89e36071fb69fd7dab71ce5842. Verified all seven payload hashes, five existing-file backups, unchanged installed RC43 base and supervisor hash; no launch record, 327876 bytes, no dependency environment replacement. Owner explicitly requested manual activation only. Existing authenticated selfdevelop_activate_update is the supported activation path; no standalone owner-authorized PowerShell installation entrypoint was identified. Do not launch supervisor.py directly or bypass admission/owner checks. Runtime RC43 remains active; live acceptance of RC44 and unknown unrecovered requirements remain pending. This post-package source receipt does not modify the immutable payload.

Stage 16 RC44: Simple Supervisor now associates same-chat objective-scoped child action IDs and verifies concrete text/JSON file predicates only from completed, reviewed, complete read_file results with matching path, content and digest. Foreign, pre-objective, unreviewed and partial evidence cannot verify a deliverable. Local-only MCP missions may conclude from both exact reviewed readbacks; existing browser-required and owner permission gates remain intact. Exact received worker URL must match the canonical saved locator before its verified status is reported. Unsupported free-form deliverables and unavailable client identity remain unverified. Source tests: 41 passed (38.56 s), including two Stage 16 fixtures; actual Windows known-folder resolution succeeded. Runtime RC43 remains active, RC44 manual installation not yet performed. Recovered scope only; original full stage specification not found. Customer acceptance pending.

Stage checkpoint: `VER/16/VERSIONINFO.md`.

## 0.32.0rc43 - Stage 15 central authorization (2026-12-09)

RC43 deployment verification (2026-12-10): owner explicitly requested activation of the existing update `392ba94215ad40e9a5e1867f33d3e298`. The initial MCP activation call returned INVALID_ARGUMENT, but durable readback showed STARTING with supervisor PID 7424; no activation retry was issued. Final update journal returned ACTIVE_VERIFIED and authenticated MCP reported runtime 0.32.0rc43. Post-deployment system health reported local and external connectors operational, Hub, MCP gateway, Guard, Guard gateway, OwnerBroker, Ollama, desktop and relay operational; no active tasks. The model was intentionally unloaded. Separate Guard status(service_id=hub) returned healthy=true, observed_healthy=true, supervisor_healthy=false, health_basis=verified_existing_services; the separate authenticated supervisor probe returned MCPError. No independent Guard supervisor admission/health claim is made. No rollback or additional restart was requested after successful activation. Customer live Stage 14 worker acceptance remains pending.

2026-12-10 continuation: RC43 remains NOT_DEPLOYED; active runtime is RC42. Published baseline `bb661ff52a6c629c92e2d88cfbf7d6af1db85dda`. Isolated candidate `fe227ae0ac8c4c4a9e447729c61449ff` revision 2: 52/52 focused tests passed in 50.24 s, source integrity unchanged; `python -m compileall -q hub` exited 0. Exact evidence: `test-cab6bd050d1b4d1b9b5be925f8ecb0fc.json` and compile task `228cc80e1ec14a39be661a1f694d5668`. The repository-root continuity protocol matches the canonical SHA-256 `0b9bef1fbaa67b973d56c37164a2a53cdee84c21e3b28a8a6f46e0e2af8b3a15`; AGENTS references it. Final candidate revision 5: 52/52 passed in 57.60 s; no source changes; evidence test-28ecede6244c499d82bcf7d00f0266a2.json; semantic review approved source/docs only. The previous candidate/approval is historical, not authority for this new revision. Release staging returned INVALID_ARGUMENT; installed RC42 still classifies candidate_stage_release as protected. No staged release ID was observed. This worktree-based candidate contains documentation-only changes relative to its baseline, so control-plane prepare against it would not be a complete production update. Production-target control-plane package PREPARED / NOT_DEPLOYED: update `392ba94215ad40e9a5e1867f33d3e298`, candidate `d6b13f77595848709cb99758ca76db74` revision 2, source commit `8f9be2d4c849c40ff5d5df2d46f43dc303d2b93a`; four selected test files 29 passed in 20.58 s, evidence `test-3e782252de754e9dbe55b7892ed59c3c.json`, compileall exit 0. Full five-file worktree verification remains 52/52; changed existing Stage5 fixture was not re-certified against its older production baseline. Package path `E:\AI\control-plane-updates\392ba94215ad40e9a5e1867f33d3e298`; manifest SHA256 `c09d28ad5bc588d61ea4c15b5137445efa0bc5290920c1b1ac195530212f8916`; supervisor SHA256 `87f6f4830d21be3899a161f587911d949b36b7ebe5e5e080301f74b9ef3407fd`. Verified 16 payloads and 12 backups against unchanged production, no launch record, 2162647 bytes, no dependency environment replacement. Production-only service ownership fix and its local history retained. The separate patch-worker candidate_stage_release call remains blocked; the separate Guard connector status lookup for this control-plane ID returned INVALID_ARGUMENT, so independent Guard-journal registration/approval is not claimed. This receipt is a source-doc-only post-package record; the immutable payload is unchanged. Owner manual activation requires the existing authenticated owner/Guard admission checks and idle tasks; do not bypass any protected gate.; no activation, deployment, stop or restart is authorized in this session. CUSTOMER_ACCEPTANCE_PENDING.

- Added a closed central authorization registry for Owner, Development, Runtime, Automation and Identity actions, backed by the existing OwnerBroker policy store and audit trail.
- Reusable FULL policy decisions now cover authorized Development maintenance and Automation operations; ASK remains one-use, SAFE remains read-only, and revocation/TTL/task scope remain enforced.
- Owner policy changes and broker installation remain protected Owner operations. Release staging, activation and recovery map to Development maintenance policy once RC43 is active.
- Simple Supervisor connect/activate now consume Automation policy independently from exact conversation identity verification. A policy grant never substitutes for a trusted URL and matching browser target.
- SelfDevelop records broker-backed Development decisions without treating user_confirmed as owner identity.
- Focused source verification: 46 passed in 44.92 seconds. Candidate a2bb308cf3f34c5684205f87be8f1163 revision 1: 46 passed in 46.85 seconds with syntax and integrity verification.
- Deployment is blocked at the one-time RC42 bootstrap: the installed RC42 adapter still requires exact Owner approval for candidate_stage_release. No protected gate was bypassed. Installed runtime remains RC42 until the authenticated owner approves staging and activation.
## 0.32.0rc42 - Stage 14 connection-only repair (2026-12-09)

RC42 Stage 14 connection-only repair. Reuse the existing worker URL candidate when no canonical locator is present; preserve the authenticated local owner confirmation gate. Existing supervisor details now has a connect-only confirmation button, independent of automation grants, with revision and target checks. MCP returns structured owner_confirmation_required or blocked errors instead of generic tool failure. Desktop, inventory, observation and binding failures have distinct states. Six focused tests passed; RC42 deployed ACTIVE_VERIFIED through Guard update 94cdd38e8d004d50a2a21a9203526ecb; source c4895aeb161c74b40fb5914c258237f505db1554; 23/23 mandatory tests passed in 30.88s; Hub healthy. Live readback of existing customer test supervisor preserved its received candidate, revision 3 and disabled automatic grants. Actual MCP worker-connect call now returns structured owner_confirmation_required HTTP 409 with exact local confirmation requirement and connect-only action; no tab opened or message sent. Owner-confirmed exact target reuse and binding passed isolated fixture only. Next owner selects existing Simple Supervisor details and presses Confirm exact worker URL and connect, verifies URL, then read back browser binding. Do not impersonate owner or change send grants. Stage 14 remains IN_PROGRESS. RC41 external URL receipt was customer-tested; RC42 live connection still requires owner confirmation. No send or continuation changes.

## 0.32.0rc41 - Stage 14 locator reception (2026-12-09)

RC41 Stage 14 locator receipt only: Simple provision accepts the actual worker URL in existing expected_url argument even if not yet linked; persists it in existing supervision record and exposes worker_received_url, worker_url_received, source and verified distinction. Existing saved locator reused automatically. Unverified candidate remains subject to existing owner verification; conflicting or foreign linked URLs rejected. No navigation, send, continuation or grant changes. Five focused tests and compile passed. RC41 deployed ACTIVE_VERIFIED via Guard update 6654fd0f36f84f6ea8a387caa1b17378; source 53ad6be56c916e99794b992bd60075d60782ac5d; mandatory 22/22 tests passed. Live MCP provision of the existing paused developer Simple supervisor returned worker_url_received=true, exact existing saved locator and verified=true; readback confirmed same supervisor, revision 6, lifecycle paused, no automatic status, continuation or send. No browser operations performed. The unlinked-URL reception path passed isolated gateway-to-server regression, not a new live external-chat test. Next user acceptance: external chat passes its own actual available URL via expected_url, then verify worker_received_url only. Automatic identity discovery where provider does not expose it remains unresolved. No further Stage14 functionality requested in this narrowed repair.

## 0.32.0rc40 - Stage 14 activation repair (2026-12-09)

RC40 Stage 14: one protected owner activation action for an exact saved URL, owner-confirmed reported candidate, or owner-selected existing embedded tab (no manual URL paste). Native target inventory is independent of renderer attachment; selected target is revalidated before binding; no automatic grant until exact browser binding succeeds. Bounded status and continuation use existing owner-session gate. Four focused tests and compile passed. RC40 deployed ACTIVE_VERIFIED via Guard update d1fd797d649241f1917275dd6ec61698; candidate 573881792ca1423fa164a36dc78a6a5f rev91; mandatory 21/21 passed in 29.45s. Installed version 0.32.0rc40; Hub and Guard health verified. Source 3214e5e7e87b327ca23cad2ce95b2c1cdf213f6f. Original acceptance supervisor preserved; URL remains null, automatic status and continuation false, remote_sent false. Owned desktop IPC operational in background; direct native CDP list probe returned 8 targets in 0.12s and verified 4 embedded tabs, but subsequent Hub supervisor connection snapshot still reported browser_unavailable. Do not claim a live binding or send. Next: existing worker supplies actual identity if client exposes it; otherwise owner selects exact already-open embedded target in existing Simple Supervisor details (no copied URL) and confirms bounded activation. Missing upstream identity and required owner confirmation are genuine blockers; do not infer target or bypass consent. If Hub inventory fails during activation, inspect its exact transport error. Stage 14 remains IN_PROGRESS. External client identity remains unavailable for the original test, and no live send or continuation has been verified.

## 0.32.0rc39 - Stage 14 identity repair (2026-12-09)

Stage 14 identity recovery: existing MCP assistant replies can be submitted using local_chat_id and the exact saved user parent without a new conversation_key. Self-reported identity remains an unverified candidate until independently confirmed. Simple provision can open the saved exact worker on explicit request, and registers a non-executing anchor when no matching task exists. Correct owner feedback projection, preserve unassociated report evidence, and display candidate/missing identity in EN/HE/RU. Focused build and 3 Stage 14 tests passed. RC39 ACTIVE_VERIFIED via Guard update e8642a91589343d4b79abf56be3af540; candidate 58bc454d1bb342dca156ae8fe9df065f rev90; 20/20 mandatory tests passed in 40.75s. Installed version 0.32.0rc39; Guard healthy, supervisor_healthy and observed_healthy true. Source dbfe86319b8c586dd2c72f47a11318d3193fbf80. Live MCP session on original acceptance supervisor returned identity_report_required with existing-chat report coordinates; external URL still null, status requests/continuation disabled. No duplicate chat or permission change. Missing actual client identity remains unresolved; no end-to-end live acceptance. Next: existing worker submits its actual available identity via refreshed sync schema; if unavailable, an authorized client identity source is required. Owner approval for candidate and automatic send remains separate. Live automatic delivery remains unverified; missing provider identity cannot be manufactured by the server. Existing owner consent remains required.

## 0.32.0rc38 - Stage 14 repair (2026-12-09)

Stage 14 repair: the existing owner UI connects the exact MCP worker through the internal background browser and enables bounded status/continuation; first status-only reply may trigger one correlated continuation, subsequent continuation requires progress; unique matching task anchor reuse; read-only session exposes next action and delivery receipt. Existing owner gates and exact target checks retained. Focused Stage14 regression: 2 passed; compileall passed. Live browser acceptance pending. RC38 deployed ACTIVE_VERIFIED via Guard update b4f25aa1dd0449fda6d098a28fffedce; candidate 5f247e69dcec481bbaca0bca0e340978 rev89; mandatory 19/19 passed in 27.76s; installed hub version 0.32.0rc38, Guard healthy/supervisor_healthy/observed_healthy true. Source commit 98c2af2e20059312042fad4f82a6c6cac5dc2f2b. Live browser delivery/continuation/stop and visual UI not verified. Existing owner UI approval remains required. A unique existing matching anchor can be reused; no-task chats still require an existing task. No provider adapters added.

## 0.32.0rc37 ? Stage 14 (2026-12-09)

- Extend the existing Simple Supervisor with reciprocal MCP worker identity, exact existing browser binding, and explicit owner-approved objective/target-bound continuation of remaining deliverables.
- Correlate idle worker reports and delivery receipts, display actual send/response evidence, verify explicit bounded integer multiplication results, and preserve Advanced behavior.
- Localized EN/HE/RU controls. MCP session status exposes current grant state; enabling continuation still requires the authenticated local owner UI, not a model assertion or MCP key.
- Add VER stage checkpoints and release index; preserve previous work and record actual validation separately. Source published; 18 mandatory Guard tests passed. Following the human Hub restart, the full approved candidate activated ACTIVE_VERIFIED; RC37 runtime and Guard health verified. Earlier rollback resolved. Live customer acceptance pending.

## 0.32.0rc17 - Supervisor V2 reporting and review integration (2026-12-08)

## 0.32.0rc36 - Simple Supervisor (Stage 12)

- Add Simple supervision alongside Advanced using the existing objective store and watcher, with deliverables, status questions, sampling and idle settings.
- Add structured mission reports for mirrored MCP and browser replies, evidence projection, duplicate and loop indicators, and status-only advisory routing.
- Add localized Simple workspace controls (English, Hebrew, Russian). Preserve existing execution and sharing boundaries.
- Next: verify installed release and real cross-chat reporting; extend later stages without duplicating the supervisor.


- Integrated the existing supervisor workspace, translated EN/HE/RU controls, report observation, receipt-bound status responses, current-evidence preview and reviewer collection without duplicate mechanisms.
- Explicit autonomous ChatGPT handoff now waits for a current observed worker report and an independently observed, separately owner-confirmed no-findings review of the same evidence before completion. Local-only objectives keep their existing completion path.
- Unknown browser generation is not idle. Status-only requests and reviewer sharing retain their existing explicit owner authorization; no unattended new sharing or continuation authority is introduced.
- Development fixtures: initial integrated run 22 passed, 3 failed due to missing generation flag in the old status fixture; corrected status suite 9 passed; final report/receipt cases 2 passed. These are isolated fixtures, not live acceptance. Guard exact candidate gate: 10 passed in 24.19s; update 4babac05cf814a45be4e053227fbf1ed ACTIVE_VERIFIED. Installed Hub source version and health verified. Full autonomous unattended status and review send are not supported by the current owner consent contract.

## Unreleased - reviewer pre-submit recovery

- Added an exact-command correction route for normal MCP tasks, preserving task identity, history, chat ownership, revision checks and pending-effect fencing. The supervisor now identifies this route from recorded evidence when an exact-command task waits for review. Deployment remains pending Guard recovery.

- Reconcile an uncertain send from the exact observed reviewer transcript without replay. Accept a late exact reviewer receipt after the original share grant expires while retaining separate owner confirmation for the review. A live independent reviewer reply was confirmed by the owner and recorded as advisory only.

- Preserve a failed reviewer send in audit history and allow exact-tab observation to clear it only when no submission began, no new user message exists, the composer is empty, and the pending packet still matches current evidence. Require a fresh owner grant before any later send. Record the send failure reason for diagnosis.
- Reconcile an exact owned, unsent draft by comparing its full content and clearing it only after checking the original reviewer URL and absence of new user messages. Avoid a viewport reconnect for text-only sends, and compare editor-rendered draft content independent of whitespace.
- Reuse the already-bound browser page during reads. When the saved page or renderer is unavailable, stop without automatically reloading it or creating a replacement tab; preserve the pending delivery for explicit reconciliation.
- Preserve the Qt browser page after a transient white frame when the window returns from minimization. Do not automatically replace it with a JavaScript-disabled page or reload the same URL.

## Unreleased - Guard product source scope

- Replace per-file repair and test pins with owner-installed `hub/**`, `tests/**` and `test_*.py` scope entries. Future ordinary Hub modules and tests can be staged without modifying Guard again. Preserve exact candidate hashes, independent test interpreter, manifest, approval, protected-path exclusions, owner handover and rollback. Existing exact installed entries remain compatible.

## Unreleased - Guard pytest compatibility repair

- Use the project pytest framework for the pinned Guard staged-test target; preserve independent interpreter selection, allowed target, before/after source hashes, timeout and positive executed-test requirement. Installer checks required test imports. Guard release `0.1.1-ca6bd0a3b6874b27` was activated on 2026-12-07 through owner handover.

## Unreleased - owner-operated protected broker upgrade

- Add explicit Upgrade mode to existing native installer, with reviewed package and current binary identities, owner confirmation, retained rollback, and no configuration or policy replacement. Pin the reviewed client builds for controlled transition. The Stage 4.3 broker package was installed on 2026-12-07 after the compatible Hub update.

## Unreleased - protected consent matching diagnostic

- Add read-only comparison of exact chat, target, status-only scope and connector pairing fingerprint against recorded protected owner consent. No grant details or dispatch authority exposed.

## Unreleased - authenticated connector pairing identity

- Expose a read-only, non-secret connector fingerprint derived from the revalidated SDK OAuth context. Stable over token refresh, distinct across grants, unavailable after revocation. Does not grant owner or dispatch authority.

## Unreleased - owner feedback consent dialog

- Add a native, UAC-protected OwnerControl feedback dialog with explicit grant/revoke confirmation and exact receipt validation. No Qt dependency, new network endpoint, or change to executor permissions.

## Unreleased - native feedback consent record

- Add an owner-control-only persistent record for status-only advisory consent, exact chat and URL, connector fingerprint, bounded expiry, independent revision and explicit revocation. Ordinary executor cannot create, read or revoke these records. No dispatch authority, remote enrollment, new permissions or installation enabled.

## Unreleased - Supervisor Stage 4 identity prerequisite

- Import the already published native OwnerBroker source into the Supervisor branch. Validate OAuth access against the live stored grant, exact client, resource, scope and expiry; revalidate SDK-authenticated context against the stored identity. No owner grant, feedback dispatch or deployment enabled.

## 0.32.0rc1 - 2026-12-06 (V2 development preview)

- Select local or independent ChatGPT advisory review; inspect and import review evidence manually or use an explicitly approved OpenAI API request with a separately configured key. No local model required for external review.
- Improved Project conversation link parsing, explicit existing-tab selection, later mirrored reply recognition, local inactivity and failure observations.
- This is a preview candidate, not final V2 acceptance. Automatic second-ChatGPT-chat transport and live feedback delivery have not been verified. Claude and DeepSeek are deferred. No dependency change.

## 0.31.0 - 2026-12-05 (source release; infrastructure previously activated)

- Consolidated the released feedback supervisor and subsequent deployment infrastructure under synchronized 0.31.0 source metadata. No new dependency or behavior change in this publication. Runtime metadata activation remains separate; live environment migration and rollback acceptance are still open.

- Added an owner-authorized `hub_python` selection script tied to a verified control-plane update manifest, with protected configuration backup and explicit rollback journal. The live dependency environment switch remains untested.
- Fixed Guard lifecycle scripts to invoke the installed relay from their versioned release directory. Added a deferred owner handover so an elevated approval can stop/select the release while the actual Guard process starts as the ordinary user; release `0.1.1-9d12bd446a922fd3` completed this path with ordinary-user ownership verified.
- Activated the updated detached Hub control-plane source through update `ccd08b8283be4a45914f4bba3483b82b` (`ACTIVE_VERIFIED`). MellowCodex MCP challenge/ack and local authenticated Guard status passed. The deferred Guard rollback path and actual dependency environment swap remain unverified.
- Control-plane preparation now records update content kinds (added files, code/config, version, environment, SelfDevelop and Guard source) in the release manifest. Dependency changes remain gated until a separate environment and owner handover are available.
- Changed dependency preparation to build a separate pinned Python environment under the update journal and record lock/interpreter digests. Activation checks that Guard's owner configuration selects that interpreter before stopping services, and starts Hub/Gateway with it. On failed health, source rollback requires the owner to restore the previous interpreter before the old services restart. The owner-approved handover and live environment switch remain unverified.
- Added versioned Guard source and an owner-approved prepare/handover path. Preparing a release leaves the active pointer unchanged; handover verifies package hashes, ownership receipts and the exact relay before switching, with a journal and rollback attempt.
- Activated Guard release `0.1.1-b7d9e86eed069841` after reconciling two stale receipts for absent processes. An interrupted handover was recovered through owner checks and the official relay reconciliation path. Dependency environment replacement, authenticated external MCP verification and post-start rollback remain open.
- Updated Guard start/stop source to verify signed relay status when a lifecycle command returns no state. The follow-up release containing this change was prepared but not activated; owner handover refused an uncertain relay stop, leaving the prior release active.

## 0.30.0 ? 2026-12-05 (activated release)

- Connected the existing V2 plan store, execution-supervision service and feedback review context.
- Added structured plan editing and explicit tool-free local semantic drafting and review, shared by GUI and MCP.
- Added opt-in automatic local evidence annotations, persisted attempt deduplication, bounded inference and stale-review handling.
- Preserved exact conversation binding, explicit external-feedback authorization, stop/approval boundaries, uncertain-delivery reconciliation and independent evidence-based completion.
- Added evidence-linked documentation reminders, UI progress display, minimal settings updates and the next-objective workflow.
- Updated version metadata and source-delivery documentation. No dependency or Guard code changes.

Validation: historical revision 18 recorded 195 focused passing tests; that evidence is not certification of this later candidate. Revisions 19 onward are source implementation without new tests, per the user's instruction. Control-plane update 09a5b5b76a5742bb95c2a88117dcad56 reached ACTIVE_VERIFIED on 2026-12-05; Hub/MCP Gateway returned HTTP 200. External ChatGPT feedback and updates of Guard/dependency environments remain unverified.

## 0.29.1 — 2026-12-04

Connected registered external ownership adapters through the MCP handoff tools and Hub API. Backend names are validated; unregistered backends are rejected. A focused isolated MCP-to-API test passed (1/1) and verified destination task and file ownership. A real external project adapter must still be registered in the running Hub process before its handoff can be used.

## 0.28.0 — domain-connected MCP and task recovery — 2026-12-02

Source release: pyproject.toml and hub.__version__ are both 0.28.0. This release includes the accumulated approved source changes, task recovery fixes, service lifecycle handling, diagnostics, and regression coverage. Full suite: 1,362 passed in 285.08 seconds with pytest -q --tb=short; no failures.

Both ChatGPT MCP connections were freshly acknowledged over the new domain: MellowCodex at https://server.mellowyak.com/mcp and MellowGuard at https://server.mellowyak.com/guard/mcp. OAuth was accepted at each connector's last call, and both external round trips were verified. DNS/network inspection and forwarded HTTP returned operational evidence. The overall local health summary remains unverified because the separate authenticated Guard supervisor probe returned an MCPError ExceptionGroup and SSH-authentication evidence is stale; neither establishes an outage. The model is intentionally unloaded.

The installed Hub package interpreter reported version 0.28.0. This Git publication updates source only; it does not restart or deploy services.


## Unreleased — owned service lifecycle repair — 2026-11-26

- Supervisor V2 development: include actual latest mirrored reply excerpt and stable local activity evidence in the human-inspected ChatGPT preview; explicitly disclose the excerpt and reject stale review results. No inference of remote chat idle or automatic send authority.

- Supervisor V2 development: explicit selection of an existing browser conversation saves its verified locator without copying a URL. Recheck the tab before saving; restore exact ordinary or Project conversations. Does not send, authorize or connect a second reviewer.

- Supervisor V2 development: optional direct OpenAI Responses API review of one explicitly approved current preview. Tool-free, strict structured output, local environment credential, duplicate attempt protection, no automatic retries or execution authority. UI and MCP share the endpoint.

- Supervisor V2 development: add shared UI provider selection, optional review emphasis, review preview/copy and confirmed import. Local automatic inference stays disabled in ChatGPT review mode.

- Supervisor V2 development: add selectable independent ChatGPT advisory review exchange with user-inspected preview, evidence-bound structured import, persistent review history and shared API/MCP endpoints. Manual exchange only; no browser dispatch, no live provider acceptance yet.

- Supervisor V2 development: show local inactivity based on recorded timestamps and actual tool-reported failures, without inferring remote generation, completion or permission to send.

- Supervisor V2 development: retain the latest actually mirrored assistant reply after subsequent user turns, show its bounded excerpt in the supervisor UI, and treat an unbound browser page as no link. Mirrored text remains advisory only and does not establish continuation authority.

- Supervisor V2 development: recognize actual ChatGPT Project conversation URLs and URL-bearing client keys; prevent duplicate ownership across ordinary/Project aliases. Opaque client keys still require a verified link. No change to message dispatch or permissions.

- Supervisor V2 development: add a bounded versioned provider review snapshot, plan summary, evidence-basis digest and stale/tampered context rejection. External sharing remains unimplemented.

- Supervisor V2 development: extract tool-free local semantic review into a common advisory provider contract; add deterministic basic provider and fail-closed selection. Only local semantic review is integrated so far; no external provider connection, user-facing settings or activation yet.

Hub/Gateway explicit lifecycle operations manage the Guard-owned pair. Restart drains Hub through its authenticated graceful shutdown before transport stops, preserves process ownership checks, starts the pair only through Guard, verifies both new PIDs and supervisor health. Explicit MCP Restart drains the pair; MCP Stop retains its prior Hub-preserving contract. Explicit Start/Restart bypass periodic recovery cooldown, not ownership verification. 43 isolated focused tests passed; live restart pending.

## 0.27.0 - Verified running source snapshot (2026-11-14)

Published the complete current MellowCodex application source tree (not merely one recent patch), source tests, bundled skills, pinned dependency lock and portable SHA256-verified external-tools downloader. Included adaptive bounded context reservation (16K input/output configuration), deterministic SelfDevelop required-tool completion, one-call owner-gated Skill Shop install/run and native safe computer shutdown routing. Deployed live updates `3a28f7a1c4d741a581b7bcd2dd12e0c8` and `f42e6a76caf34c118f2ef64c62249459` were `ACTIVE_VERIFIED`; four real owner-approved skill runs and three isolated install benchmarks passed. The 2026-11-14 16:49 post-boot report showed all ten local services operational and both external MCP paths acknowledged, **but Guard supervisor_healthy=false**. Detailed timings, testing and portability limits: [release notes](docs/RELEASE-NOTES-0.27.0-2026-11-14.md) and [install guide](docs/INSTALL-REPRODUCIBLE-0.27.0.md). External Guard binaries, owner credentials, model weights and local machine state are not distributed. A clean-machine install has not been independently tested.

## 0.27.0 - Unified system health status - 2026-11-13
Status retry and independent public health route hardening (2026-11-13): Added one bounded, read-only recheck of transient failures in local and MCP full-system status. A persistent probe failure returns explicit unverified diagnostics and never invents a service outage or bypasses authentication. Independent public /health HTTP 502/503/504 can now remain degraded in diagnostic coverage while a fresh authenticated MCP response establishes an operational MCP path, without claiming SSH authentication independently. Guard control-plane updates b414018659554b03b489566e534e5ca7 and 652918ce421e44fb839d9a6e20b3c0df both ACTIVE_VERIFIED. Source hashes and live HTTP 200 readback verified; 18 then 27 focused tests passed. Local new-chat status requests in Hebrew, English and Russian returned done without model inference. Generic Guard.status() with omitted identifiers and future ChatGPT auto tool selection remain separately unverified/unfixed.


Implemented deterministic status aliases in Hebrew, English, Russian and additional short expressions, bypassing inference in any local chat. The new MCP system_health_check and legacy service_health_status use the same installed service_health.snapshot backend as the native UI. A fresh authenticated MCP response can resolve inconclusive local HTTP/ownership probing without concealing confirmed failed services. Intentional model unload is distinguished from outage; public relay HTTP probe results are retained separately from actual successful MCP round-trips. The status command records time, source, reasons and connector freshness. No new dependency or data migration.

Guard update 11b6ee2c58cb4cde92a3da3efdd42e7e ACTIVE_VERIFIED, follow-up 5a29e19cd93b46f1adbb99847bafc361 ACTIVE_VERIFIED. Eleven plus twelve focused regression tests passed. Live new-chat local requests in Hebrew and English returned done without inference. Known limits: external ChatGPT MCP tool catalog refresh and auto-selection not established; a distinct public relay probe returned HTTP 503 despite working MCP calls, and generic no-arg Mellow Guard status remains separate. See docs/SYSTEM-HEALTH-STATUS.md.
## Unreleased — deterministic file-reference handoff — 2026-11-12

Added task-bound, file-state-checked references to `list_files` and optional `ref` input to `read_file`, preventing path retyping from silently redirecting the selected file. Entries are checked against the latest persisted task listing and resolved before original owner-policy and workspace checks; legacy `path` remains valid. Added regression and ToolRunner integration tests. Candidate only, not yet activated.

## Unreleased — dense browser packet correction — 2026-11-12

Compact repeated null/default DOM fields and JSON spacing while preserving selected controls, checkbox state, options and mandatory instructions. Candidate d3dec9643f3b4736a7bd861e2f41a1dd revision1 passed21 focused tests and update de4a3275727144938caf26a48bae37b0 is ACTIVE_VERIFIED. Real-site inference now ran (2832 actual input,3195 estimated) within4096 context without changing model allocation.

Actual Comics reconnection completed with operator assistance: local task909704379f6a495594bdb165e6b619e2 opened YouTube connection and selected the existing Google account, but repeated rejected actions after an unresolved transition; cancelled to stop its loop. Operator then selected the Comics channel and Continue screens using the existing embedded-browser tools. Callback showed channel connected; an independent authenticated YouTube read returned50 videos for UCkLhl5wB--tBWAN6ZgeAWRw instead of expired authorization. No publication/deletion occurred. This is NOT independent local-model acceptance. Remaining defects: stale snapshot after hash-route changes, decorative visual target selection, and failure to reconcile intermediate transitions. Pending cancellation action was reconciled with observed evidence without replay.

## 0.26.0 — Local UI-TARS browser driver — 2026-11-12

Installed optional UI-TARS 1.5 7B Q4_K_M browser driver using a local llama.cpp OpenAI-compatible runtime. Existing normal/code model choice, task runner, permissions, source-bound screenshots, current DOM targeting, cancellation, uncertain-action fencing and entity-bound completion remain authoritative. No new Python dependency or data migration. Includes compact browser decision evidence, native/web routing corrections and desktop-tool disclosure from the preceding browser effectiveness candidate.

Controls: Settings > local model > browser driver; select UI-TARS local. MCP model_settings_status/model_settings_command use the same persisted browser_driver field and validation. Browser-runtime availability is separate from the primary Ollama model's loaded state. Local runtime is installed in E:/AI/tools/ui-tars-local and requires start-gpu.cmd; automatic startup is not implemented.

Actual failures fixed: screenshot coordinates returned inside ref; duplicate historical tool-evidence text inflating packets after old images were removed; copied browser_act syntax and stale observation identifiers. Translation validates current targets; stale identifiers remain rejected. A malformed proposal gets at most one model correction before any input is sent, and both calls count toward usage.

Deployed agent-owned acceptance e38baed90ee24990bcaf2b586f077237 completed navigation, English Continue, Russian Продолжить, Hebrew שמור and exact fresh outcome verification "Orion saved successfully" without external feedback or manual steps. Browser assessment recorded verified=true, fresh_operation_verified=true and entity_verified=true. Final protocol candidate0124139271034caba0d7a0215a609a17 revision1 passed19 focused tests; update946da71bcca142ccb5f6122a291f49d7 ACTIVE_VERIFIED. This is one disposable multi-screen workflow, not a broad multilingual/site benchmark.

Successful task:8844 input/105 output tokens across5 model calls, approximately30 seconds from task creation to final assessment. Four visual inference request round trips total8.734 seconds; the fifth text assessment latency is not separately recorded. All five development acceptance attempts, including four failures, total30642 input/250 output tokens across14 calls. Diagnostic proposal-only replays are separate from these task totals. No comparable Qwen run or general speedup claim. Accounting remains estimated before inference and measured from provider usage after inference.

Runtime readback: ui-tars-local available; Ollama models=[] (Qwen weights retained, unloaded); GPU7150/8192 MiB at sampled post-run check. Preserve headroom: normal/code tasks can still load their primary model; automatic cross-runtime VRAM arbitration is not implemented.

Limitations: browser-only; visual points must map to current DOM controls, so canvas-only targets/arbitrary desktop gestures are unsupported. External-feedback mode, real-account login, downloads, broad-site reliability and reboot/autostart not validated in this release. Unsupported or over-budget tasks fail explicitly. No human-level autonomy claim.

Deployed parity update71a6fd237ee94517925e87da2959403b is ACTIVE_VERIFIED; seven focused parity/protocol/packet tests passed. Native Qt settings were refreshed and showed UI-TARS selected/active plus primary model unloaded. Installed registered MCP status/get handlers returned the same saved/effective selection and runtime availability. The current ChatGPT cached catalog does not expose those newer tool names, so this is installed-handler verification, not an external ChatGPT invocation.

Release packaging:32 focused tests passed from the clean0.26.0 release worktree; git diff --check passed. Provider source matches deployed behavior (one whitespace-only line normalized with AST equality).

Evidence: E:/AI/artifacts/ui-tars-acceptance-20261112/acceptance-results.json, task action log, runtime install manifest/SHA receipt in E:/AI/tools/ui-tars-local. Existing chats/projects/skills/permissions/browser profile retained; no history deletion.

Rollback: switch browser_driver to default through UI or MCP; no schema downgrade or model deletion. Stop only the owned UI-TARS runtime when no browser task is active before loading another GPU model. For code rollback use a reviewed reverse candidate and the existing Guard workflow; do not restore the task database. Physical rollback/reboot are not claimed.

## 0.25.0 - Desktop launch from running services - 2026-11-12

Add desktop_status and desktop_open in MCP and the local agent, including browser mode. The same backend powers the UI browser button. Start the installed Qt desktop on demand, reuse the existing singleton/profile, verify owned process + native IPC + browser CDP before reporting ready, and show the window when requested. Stable request IDs, cross-process admission and a startup grace period prevent duplicate/uncertain launch replay. No model inference needed for MCP launch; no arbitrary executable, elevation, network setting, model setting or permission changes.

Validation: 18 focused tests passed on final candidate867bb7f9e5c84866be06807223dcf0e0 revision2. Update b6af9d0129da49f780369e23a9c1c5ee is ACTIVE_VERIFIED; running API0.25.0. Agent-owned task66fbb1f4d2684d669c82f10ea1552cb2 observed no desktop, launched it through desktop_open, verified owned native IPC + CDP + visible window, then read the restored browser tab. Start-to-ready took5.93seconds for this single sample. Installed MCP handler and UI focus backend readback passed; concurrent requests produced one operational result and one bounded starting response, retaining the same PID. Reusing a request ID did not replay launch. External ChatGPT tool catalog refresh and literal UI button click were not tested; backend/native UI response was. Session-zero and power-transition rejection are mocked; locked-session, reboot, hung-GUI recovery and full rollback activation are not claimed. Existing hung/unverified processes are reported without forced termination. No browser profile or application data was deleted.

## 0.24.1 - Safe shutdown identity correction - 2026-11-11

The first requested safe shutdown stopped Ember, then correctly blocked before Windows power because strict boot-time float equality rejected a same-boot sample differing by about 64 microseconds. Use a 10 ms finite numeric tolerance; distinct boots and invalid markers remain rejected. Recognize a configured venv launcher reporting a temporary cwd only when its direct trusted interpreter child has the exact invocation and configured source cwd. Foreign listeners/processes remain rejected. No forced Windows close, authentication, permission or dependency changes.

Validation: 26 focused tests passed; update cb68c052f4184ba7baeb7e2b0b7df93f ACTIVE_VERIFIED. Running API reports 0.24.1. A separate process accepted the same boot marker, failed transitions remained inactive, actual Hub/gateway/desktop launcher pairs were verified owned, and read-only Stop all preflight passed. The original blocked operation never dispatched Windows power; a new explicit request is required. Physical power-off is not claimed from a disconnected MCP connection. Roll back this patch through a reviewed reverse candidate based on commit 03d8451cc4c16a61c6f7ac7f11f6a506c63d0d66, preserving state, using the documented candidate/test/Guard workflow.

## 0.24.0 - Browser task evidence and recovery - 2026-11-11

- Preserve actionable controls under bounded tool results; expose DOM headings, checkbox state and coherent screenshot provenance. Keep execution URLs private and OCR secondary to exact DOM labels.
- Use browser-specific instructions and progressive tool discovery, with stage-aware disclosure and source-backed entity choices. Visibility does not change authorization.
- Distinguish not-dispatched, pending, observed and uncertain input effects; retain completed actions across resume and reject unsupported completion claims.
- Preserve corrections/review feedback across resume, allow one fresh read after historical loop counts, and bound unchanged reads and repeated rejected assessments.
- Expose Task guidance on browser/desktop task cards using existing revision checks.
- Normalize literal Unicode and UTF-8 encoded URL components without decoding reserved separators; invalidate stale target/observation state after desktop replacement.
- Reuse existing checkpoints, SQLite actions, browser adapters, discovery and independent SelfDevelop/Guard deployment. No dependencies or migrations added.

Validation: complete local-agent-owned disposable workflow passed without feedback; assisted recovery and Hebrew/English/Russian page reading passed. Same-goal single-case comparison: 140,035 to 86,662 actual input tokens (38.1% less), 18 to 12 model calls, 538.924 to 277.218 model seconds. The earlier run failed verification; this is not a controlled general performance benchmark. Latest focused correction: 14 tests passed. See VALIDATION.md for all samples and failures.

Known limitations: multi-site planning can stall; RBC hung the native GUI and its root cause is unresolved. One owned-GUI recovery restored CDP while retaining the profile. Original OAuth renewal and full rollback activation are not verified. Previous development notes below are historical, superseded by this release entry.

## 0.23.0 ? 2026-11-11
Added MCP resume_task and cancel_task with chat binding and revision checks, using existing task control. Added delete_task_preview and delete_task: explicitly removes a terminal task from chat history only, preserving task audit, artifacts, files and memory. Not secure erasure. Active/uncertain tasks are blocked; cancelled tasks cannot resume. Existing stop_task retained.
Validation: four targeted tests passed; Guard update 446d93a303bf4f9db56fae17070a370d ACTIVE_VERIFIED; installed registered MCP handlers previewed actual cancelled task and rejected cancelled resume, stale cancel and unconfirmed deletion. No user task deleted. Successful execution of a resumed browser/OAuth task remains unverified. Refresh connector tools to discover newly advertised names. UI retains existing resume/cancel; deletion currently available through MCP/backend only.

## 0.22.1 ? 2026-11-11

Sidebar projects now sort by latest non-archived conversation activity; project conversations and the lower conversation list sort newest first. Timestamp changes invalidate the sidebar render cache. Wider sidebar and flexible independently scrollable lists reduce wasted space. Pinned markers remain visible without overriding recency. No stored conversations or projects modified.

Validation: actual installed Chromium parsed the script and passed deterministic recency/promotion cases. Static assets installed without restarting services or user browser. Actual shell refreshed, sidebar width 290px, project area 280px and chat area 208px at a 932px viewport. Live DOM order verified against timestamp-derived inventory. Backend deployed through Guard update 0d6f3f6500684fc2866eb5536fb28fda; task and mirrored-message activity included. No physical power actions performed.

## 0.22.0 — Safe computer power and Windows startup — 2026-11-11

Tracked task: 4bc1b4b13f6641d8abf8dbe1c10d4ff7. Runtime deployment 908598faa17a4192bb42251f7edd499b: ACTIVE_VERIFIED. No new dependencies or database migration.

Added computer Shutdown and Restart, distinct from Stop agent services. The durable existing service controller admits one operation, records progress and dispatch intent, drains Ember through its existing busy/ownership-aware manager, gracefully drains Hub tasks/terminals/downloads and managed models, stops owned MCP/Guard/SSH/Ollama services, closes the owned desktop, and only then requests Windows power. Failed or unverified stops block the Windows request. Windows uses /t 0 without /f; unrelated apps are not force-closed. Uncertain power requests are never automatically replayed.

Added one revisioned startup preference shared by UI, native/offline controls and MCP. The current-user Limited logon task starts the managed agent stack and desktop; optional Ember image models are not started. Automatic recovery respects disabled startup on a new boot, preserves owner-stop markers, and can continue recovery in an explicitly started current session. Startup changes do not stop running services or grant owner permissions.

Controls: Settings > General > Windows startup and computer power; Health & Services offline desktop entry; top health indicator, Tools and tray menus in a newly opened shell. Existing desktop/browser was preserved, so already-running native menus load the update only when the shell is reopened. Ordinary local-chat tools and five MCP tools use the same backend; native tool authorization retains the existing owner gate.

Verified: 23 focused regressions; real Ember preview (four standard services running, two extended stopped); deployed registered MCP handlers against HTTP; startup disable/enable with Windows task readback (final enabled, revision 2); stale revision and unconfirmed power rejected with HTTP 409; actual Windows native and deployed web controls, both restart confirmations cancelled before dispatch. External MellowCodex MCP continued working after deployment. Evidence: E:/AI/artifacts/safe-power-20261111/deployed-settings-readback.json and deployed-ui-readback.json; screenshots alongside. Candidate test receipt: 6289f8b84c464414bc3f4f4b44cfa20e/test-f39f1b4ae8654d23a09ad4626994d3ee.json.

Limits: no physical shutdown, reboot or subsequent Windows logon was performed. Full safe-drain order and failure gates were tested with effect sinks isolated; actual full Ember/agent drain was not performed during this release because live work was preserved. Local generation-model natural-language selection was not exercised (inference remains intentionally disabled); tool visibility, authorization classification, dispatch and UI paths were verified. ChatGPT may need connector tool refresh to see newly advertised tools. A Windows accepted request is recorded as windows_requested, never as physical completion. If Windows is cancelled by an unrelated app, inspect the durable operation and explicitly recover services; no automatic repeat of the power request.

Rollback: first disable the new logon task through the shared startup setting while 0.22.0 is running. Prepare an isolated candidate from the prior release 742efe5179a356516c029d39fdeee41440729b10 and deploy through the existing Guard reviewed workflow, restoring only changed source files from the update backups if needed. Retain state, operation journals and all user data; do not downgrade/delete databases. The older recovery scheduler follows the older startup behavior. Do not treat activate_update(recover=true) as an arbitrary rollback API.

## 0.21.0 — Health & Recovery — deployed 2026-11-11

Task: ef06b2b4072a4ab6ac89fba87e9473ec. Runtime/API/MCP version: 0.21.0 (120 advertised tools). No dependencies added.

### Established causes and changes
The old panel conflated Guard API availability with supervisor coverage, kept one remote-proof record, skipped Repair postconditions, and did not dispatch CLI --status/--preflight. Windows also intermittently omitted an accepting PID: one missing sample followed by two verified PID samples caused a safe but unnecessary Stop rejection. Read-only ownership observations now retry twice; foreign owners still fail immediately.

The shared native/UI/MCP backend now separates process ownership, local API, IPv4/IPv6, routes/DNS, SSH authentication, forwarded HTTP, connector OAuth/external round trip, supervisor coverage and model inference state. Manual Check uses the installed SSH identity with strict known_hosts and a read-only command; no raw SSH logs or tokens are retained. Background checks do not launch SSH authentication probes. Connector evidence has age/last success and expires as stale, not disconnected. Guard OAuth failure affects Guard only. Restart invalidates affected current proof while preserving last success.

Per-service controls and explicit global controls use existing lifecycle mutexes, dependency management, task-impact checks and durable operation IDs. Duplicate active requests share one operation. Repair reconciles only absent supported services and verifies the result; healthy services and intentional stops are preserved. Reset previews stale operation IDs and removes only the disposable health snapshot; it never deletes application data, credentials, permissions, stop markers or action logs. Reconnect directs the owner to the affected ChatGPT connector; it does not complete consent locally.

### Actual verification
- 24 focused health checks passed; after the final read-only ownership correction, the 20 affected checks passed. Existing acceptance tests were not rewritten.
- Four existing independent supervisor activations returned ACTIVE_VERIFIED: 0e2fe9884ba049ea842f92b2276f596e, 523e695155bb49e2972c9369d390b161, 34831643c41d42c68e2de02f9e038b71, febb20281e884291a55b4bedbb46a70b.
- Controlled MCP Stop 274876342147a5b33d4d27aa167af2c8 and Start a95d5cfb077937c7a911a353400268d7 completed. An actual external MCP call failed while stopped and succeeded after restoration; Guard also answered without reauthentication. Scheduled reconciliation respected the intentional stop. Hub, desktop/browser and Ollama PIDs were unchanged during the exercise.
- Actual Windows offline panel remained visible/useful during MCP shutdown: 10 rows, 50 row actions, seven columns, unsupported actions disabled. Final native top-indicator/Tools/tray integration and a real Check-all button produced completed operation 5b0085fc9176f1e6460eecb893b5dc24.
- Registered MCP handlers called the deployed authenticated Hub API successfully; duplicate Check requests shared cd033495a71f6d89d643c2e585925d5f. A direct local MCP attempt using a Hub key was correctly rejected by OAuth and was not bypassed. External MCP transport was verified separately through real connected tools.
- Deployed Check e982519cfa30644257d210889708ed62 verified SSH authentication. Reset fa975f2bf8e04bf4b22fb2be66b84457 completed without changing stale operations. Final Repair f0b2512bf5974d88235aa1626c15e808 left every service unchanged and requested only fresh external proof after its two-minute expiry.
- All 104 existing chats, 10 projects and 1,449 prior task IDs remained present. Protected configuration/credential hashes matched. Inference stayed disabled and the model was not loaded. No skill, permission or user-work deletion was performed.
- Read-only live candidate snapshot: 4.08s. Expanded SSH/DNS/IPv4/IPv6/forwarded-HTTP check: 5.05s (different scopes, not a performance comparison). Public HTTP200 verifies forwarding, not an authenticated MCP round trip.

### OAuth investigation and honest limits
Guard stores opaque-token hashes and grants in its independent private SQLite file outside release directories. Refresh exchange uses BEGIN IMMEDIATE and single-use tokens. Installed defaults are 900s access and 86400s refresh/grant lifetime; the grant expiry does not become permanent on refresh. Existing expired and current grants were observed. Bounded available logs contained no invalid_grant cause. No evidence proves that reboot erased auth, signing material changed, or a refresh race caused this incident. This controlled normal service restart preserved current external Guard authentication.

No computer/router reboot, locked-desktop acceptance, destructive reset or whole-agent Stop-all with active work was performed. The incident's router-versus-server cause remains unknown. ChatGPT consent cannot be automated. ChatGPT may need to refresh its cached tool catalog to expose newly advertised tool schemas. The existing desktop/browser process was deliberately preserved: its already-imported native panel refreshes to new code when that shell is next reopened. The updated standalone desktop shortcut is available immediately.

### Controls, evidence and rollback
Open **Mellow Health and Services** on the desktop, or the native health indicator / Tools > Health and Services / tray menu in a newly opened shell. The standalone command is pythonw -m hub.service_health_ui from the repository and works without MCP or Hub.

Evidence: E:/AI/artifacts/health-recovery-20261111 (transport-e2e.json, offline-ui-readback.json, final-ui-readback.json, final-deployed-verification.json, final-repair-readback.json, candidate-final-network.json, oauth-log-inspection.json). The first safely rejected Stop attempt is retained separately.

For rollback, create a fresh isolated candidate from the installed source and restore the pre-task runtime files from E:/AI/candidates/511a3c49563c49fbb39fe89b60a3264b/source; test and activate through the same prepare/activate supervisor while tasks are idle. Its changed-file backups/journals remain available. Do not overwrite live processes, reset the dirty primary checkout or downgrade/delete the task/OAuth databases. New diagnostic evidence can remain on disk. Packaging version-only metadata is synchronized separately because the existing runtime deployment rejects dependency-manifest changes.


## 0.20.0 deployed verification - 2026-11-10
Before: deployed0.19.0 retained optional long tool/history content under an effective262100-token context. Existing memory and selective tools were already present; this release extends them.
Implemented: shared estimated bounded packets, protected text corrections including older screenshots, current visual evidence, complete tool groups, source-bound compaction, incremental SQLite working state, explicit chat/project pins, and shared UI/MCP settings. No dependencies added.
Deployed through the existing independent SelfDevelop/Guard supervisor:094c145de50b46d9a60b3498e24cc3e7, then final narrow correction437d632625f840a4b7af8f5e378b23c0; both ACTIVE_VERIFIED. Final actual API and MCP version0.20.0,119 tools. Runtime candidate b14b335b2896486d94fe78132afc7c53/r15 plus b1bd937823db4a1da428961a362e8c85/r1.
Validation:34 focused tests; final affected21 tests. Actual deployed normal task bb0d78c5b26a4f848b1bd2627819679a completed one read_file and returned CONTEXT_DEPLOYED_7419. Two calls:10358 input/88 output,14.8977643s model-reported total. Estimates8472/8942 versus actual4888/5470; estimated accounting remains explicit. No extra summarization or embedding inference.
Paired final-packet sample:19621 ->8205 actual input (58.2% less, n=1 pair), wall11.297 ->16.343s. This is not whole-task savings and does not demonstrate latency improvement. No statistically meaningful percentiles or CPU/RAM/VRAM savings established.
UI readback: actual deployed dialog displayed bounded policy and5470 last actual input, no UI error. Source expansion passed. Legacy/shadow/bounded setting transitions persisted through shared validation. Completed task and diagnostics survived final service restart without replay.
Preservation check:103 chats/9 projects before;104/10 after one disposable acceptance chat/project. Task/history counts increased; no data deletion, permission change, model context increase, or model unload was performed.
Controls: conversation memory dialog -> Context & Memory. Final policy bounded, working target12000, configured/effective measured context262100, output512. Rollback setting: context_management=legacy; retained evidence needs no downgrade.
Standalone Guard stage37025ce5c58f49e5bb44d377683b57b4 was not activated: its fixed loopback Hub launcher does not own the installed0.0.0.0 listener. Existing supported supervisor was used; no Guard policy was changed.
Remaining limits: compatible exact tokenizer not established; multimodal token reserve uncertain; full-task30% target and multilingual semantic recall benchmark not established. Semantic retrieval intentionally not installed. Synthetic scope/cancellation/restart regressions are distinguished from the bounded live read workflow.
Evidence: E:/AI/artifacts/context-engineering-validation-20261110 (deployed-live-result.json, paired-actual.json, deployed-ui-readback.json, deployed-context-memory-ui.png, final-runtime-verification.json).

## 0.20.0 - 2026-11-10
- Added bounded/shadow/legacy inference packets with protected user corrections, complete tool exchanges, current images, source expansion and visibly estimated calibrated accounting.
- Reused SQLite events for incremental revisioned task working state, failure references and separate verification/deployment observations.
- Added explicit chat/project memory pins with source hash/supersession filters and shared HTTP/MCP/UI settings.
- Added Context & Memory controls in the conversation memory dialog. Legacy rollback retains all durable evidence.
- No dependency, model-context-size, owner-policy or inference-engine changes.
- Validation measurements and remaining limits: see docs/CONTEXT_MEMORY.md. Release installation is recorded separately from candidate tests.

## 0.19.0 - 2026-11-10

- Add native health/rescue panel, top indicator, Tools entry, tray controls and offline desktop shortcut.
- Extend the existing reconciler and ownership-checked stop helper with per-service actions, durable receipts, shared locks and persistent intentional-stop markers. Explicit actions wait up to 30 seconds for scheduled recovery.
- Separate process, port, authenticated API, SSH tunnel and expiring remote MCP evidence. Guard healthy=false remains a visible warning even when its authenticated MCP API responds.
- Fix controller completion blocked by inherited pipes, Windows accepting-PID attribution, and recognition of the existing supervisor's Hub invocation.
- Preserve tasks, browser/session data, Skill Shops, network settings and owner protections. Whole-agent stop requires task-impact confirmation and graceful quiescence.
- Deployed and loaded in the Windows shell. Real panel/Tools/tray interactions, MCP Stop under scheduled recovery for 70 seconds, Start/Restart, Hub-offline panel opening/restoration and remote MCP roundtrip verified. Catalog retained 23 skills and 100 capabilities.
- Twelve focused tests passed; final stop-helper change passed eight relevant tests. No reboot, locked-session or destructive whole-agent shutdown was performed. Existing ChatGPT tool discovery still needs refresh for the new named tools; the shared API was exercised through the existing MCP local runner.

## 0.18.1 - 2026-11-10

- Keep browser control references ahead of page prose in small-model evidence. Report omitted controls and support focused browser_observe(query=...) instead of guessing.
- Accept a unique exact accessible name from the current observation when a model supplies it as ref. Ambiguous names, stale observations, covered/detached controls still fail before input; no fuzzy matching or action replay.
- Bound page text to visible text nodes and expose bounded select options; preserve observed link URLs.
- Validation before activation: 26 focused browser/context tests passed, three Node-dependent fixtures skipped because Node is unavailable. Actual Qt snapshot retained all 22 viewport controls.
- Agent-owned end-to-end acceptance and deployment are pending; adapter checks do not prove completion. User model context setting is unchanged.

## 0.18.0 - 2026-11-10

- Persist selected browser elements/regions with stable numbers and optional unique names; add native saved-elements list, rename and multi-reference draft handoff.
- Resolve named/numbered references in local chat into bounded snapshot context and images. Share the same registry with MCP browser_selections and browser_selection_rename.
- Reference-only handoff works when the draft already contains five attachments.
- Five focused registry/conversation tests passed. Native save, UI/MCP rename/readback, Hebrew/English two-reference resolution and draft handoff verified. External ChatGPT tool discovery still needs refresh and was not verified.
- Preserve existing skills, renderer and conversation state. Snapshots require fresh observation before actions. Source metadata takes effect on the next normal process restart.

## 0.17.0 - 2026-11-10

- Add internal-browser Select element toolbar mode with hover highlight, click selection, drag-region capture and Escape cancellation. Selection clicks do not activate page links/buttons.
- Add native screenshot/DOM/CSS preview and instruction entry. Explicit attach prepares a conversation draft with two library-backed files; it never automatically submits a task.
- Add read-only MCP browser_annotations discovery of saved selection artifacts, retrievable with get_file.
- Keep bounded metadata, omit form values/query/fragment and document viewport/iframe/shadow-root limits. Preserve existing renderer, profile, tasks, 23 skills and 100 capabilities.
- Actual native toolbar, element preview, instruction/attachment handoff, region preview and Escape tested; existing attachment tests passed. Source version metadata loads at next normal service restart.

## 0.16.0 - 2026-11-10

- Skill Shops: repair eight damaged display titles and invalid categories without changing installed packages or capability mappings.
- Add purpose-specific colorful SVG icons for all 23 installed skills, with a built-in fallback for other skills.
- Add per-skill image selection and restore-default controls; support PNG, JPEG, WebP, GIF, ICO and static SVG with bounded validation and independent persistent storage.
- Add MCP skill_icon_settings read/change/reset using the same API and persistence as the UI. No restart is required for icon changes.
- Validation: six focused tests passed; actual Qt shell loaded 23 colored icons and controls. UI PNG/SVG upload handlers, image decoding, reload persistence, reset, and MCP adapter read/write were exercised; all 23 package hashes and 100 capability IDs preserved.
- Rendering settings were left unchanged. User reports occasional remaining artifacts but accepts current rendering for now. This release does not claim to resolve that issue. Source version metadata takes effect on the next normal service restart; no extra restart for metadata alone.

## 0.15.5 - 2026-11-10

- Remove backdrop blur from the shared dialog and task-status backdrop, retaining overlay shading and modal behavior.
- A verified software-renderer comparison measured 189 callbacks in 6.05 seconds without blur, versus 28 in 6.18 seconds after restoring blur. The deployed CSS measured 186 in 6.03 seconds.
- User reported recurring artifacts in the faster OpenGL trial. Returned only the shell to a temporary software trial; existing UI refresh optimization remains active. No driver, sandbox, owner policy or persisted rendering preference changed.
- Native Settings/AI, Skill Shops category/focus, wheel scroll and resize/minimize/restore verified; 23 packages and 100 capabilities preserved. Physical artifact resolution remains unverified. Source version metadata loads at next normal service restart.

## 0.15.4 - 2026-11-10

- Avoid rebuilding unchanged project/chat navigation on every 2.5-second poll; preserve existing controls when displayed state is unchanged. Search, selection, project expansion, pinned and archived state remain part of the rendering signature.
- Avoid constructing hidden activity log bodies every 1.5 seconds. Keep summary updates, activity events and server polling; populate details when expanded. Avoid identical context/title text writes.
- Deployed app.js through the existing independent supervisor and verified the loaded code in the real Qt shell. Search, list identity, activity expansion, modal scroll and resize/minimize/restore checked. Three-minute native idle sequence and final AI/category/focus/wheel checks passed in captured evidence; physical user confirmation remains pending.
- Intermittent physical display corruption remains unresolved pending longer/user observation. OpenGL is an actual verified but temporary process trial; software rendering was reported slow. This release does not claim a proven GPU root cause.
- Version metadata synchronized in source without another service restart; runtime metadata may retain 0.15.3 until next normal restart.

## חנות סקילים — 2026-11-10

Local Skill Shops: installed and verified through the UI for installation, execution, update and quarantine removal. Existing 23 packages and 100 mapped capabilities preserved. Remote marketplaces are not connected.

# Skill Shops lifecycle ? 2026-11-10 (Hub 0.15.3)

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

- Add local Skill Shops installation, updates and quarantine removal through preview/commit API and Hebrew UI.
- Bind authorization to chat, source hashes, previous manifest and exact plan using installed OwnerBroker. Preserve prior version on failed validation; reject symlinks/junctions and stale plans.
- Include a harmless shop-demo package for acceptance. Remote marketplace downloads are not included.

# 0.15.3 — 2026-11-10 (service recovery scripts deployed locally)

- Added idempotent service reconciliation, Windows PowerShell 5.1 Guard launch, archived dead receipts, canonical loopback Hub/gateway launch, and existing owned relay reconciliation. No owner policy changes.
- Installed MellowCodex Service Recovery: current-user logon and every minute while logged in. Serialized execution; live nonresponsive processes are preserved and reported rather than killed.
- Owner approved native elevation to set MellowOwnerBroker Automatic and start it; verified Running/Automatic.
- Real acceptance: stopped the exact manually launched MCP gateway pair; scheduled recovery started its canonical replacement and a real MCP model_memory_status returned loaded/inference_enabled true. Subsequent scheduled run returned zero with all five ports reachable. Existing Hub and desktop preserved.
- No reboot, logged-out or locked-desktop test performed. Logon task requires a logged-in user; broker is a Windows service. Existing legacy Hub ownership is not migrated by killing it. Live hung processes and foreign listeners require diagnosis. Metadata loads on next normal Hub restart. Publication pending; workspace contains unrelated concurrent edits.

# 0.15.1 — 2026-11-09 (local installed Hub release)

- Hub runtime version updated from 0.15.0 to 0.15.1 after the separately owner-approved MellowOwnerBroker native duration package installation. Previously integrated desktop owner button SHA pin matches new native helper. No administrator shell or owner-policy write capability was added.
- Installed native Control, Service, Client SHA checks passed; service Running as LocalSystem. Owner-approved installation receipt confirms service_updated_running and policy/config preserved. Normal client status reports server_identity_verified true, policy_revision 1 and global Full as the owner's previous choice.
- Protected native form source supports chat override duration selection in minutes, hours and days with planned expiry preview. Actual visual appearance, a new owner-applied override and expiry runtime were NOT independently exercised; owner policy was not changed.
- Guard-owned Hub update 106f7adff4ef417ba8b442992b1786f6 is ACTIVE_VERIFIED and Hub healthy. Guard focused test_task_recovery.py: seven tests executed, verified true, exit 0. No broad test suites.
- Background file/service inspection and Guard update succeeded without using desktop capture. Execution while Windows is actually locked, generic unattended elevated native maintenance and public release publication remain unverified or unsupported. Windows UAC stays owner controlled.
- This is local release metadata, not a public release. Earlier Unreleased notes below are retained intact.

Unreleased — 2026-11-08: isolated SelfDevelop candidate fixes non-string `command` validation in `correct()` before `.strip()`, retaining shell/blank/length/timeout guards and module docstring. Added three non-string regression cases (`None`, `123`, `True`) verifying `ValueError` and unchanged task state/revision/result. Original three focused modules: 21 passed in 8.20s (candidate revision 1). Production activation, MCP reconnection and autonomous development not yet verified.

Unreleased — 2026-11-07: moved large task status cards out of the conversation into a header-accessible dialog; added recent-activity dashboard, task/chat navigation and fresh-state pulse. Prevent dashboard refresh from rebuilding unchanged rows and disrupting clicks. IAB verified dashboard, details dialog and technical event expansion; no active execution animation was exercised because no task was running.

<!-- MCP correspondence update, 2026-11-07 -->
MCP direct context reads now persist in the explicitly linked local chat, including read-only questions. Added sync_conversation_message for automatic stable-key chat creation and visible-message mirroring. Compact operation summaries expand into technical details. Development validation: four focused fixture tests passed; public ChatGPT flow not yet verified.

# Unreleased

- Conversation task cards now expose a prominent animated activity indicator, current wait reason and phase elapsed time. Clicking or keyboard-activating the indicator expands technical evidence. Freshness is tracked per task; stale updates stop motion. Reduced-motion preference is respected.
- Added stable external conversation bindings, request presentation/attachments, light/dark task cards and native browser hide control. Added repeated successful-read detection returning incomplete work to director review.
- Validation: five focused conversation/progress-guard tests passed; JavaScript syntax check passed. Live animation acceptance and image transfer end-to-end remain pending; no completion or release claimed.

# 0.15.0 — 2026-11-07

- Added native fast source indexing alongside the separate APC-derived baseline: persisted SHA-256, incremental parsing, paged maps, source search, relationship candidates and explicit parser coverage. No new APC source copied.
- Added bounded project briefing and exact source delivery to a director. Structured map/source/patch steps use the existing runner without local-model rewriting and end awaiting director review.
- Repaired PLAY objective reuse of an already linked conversation, narrowed context-read tool scope, and prevented failed pre-dispatch guidance from leaving queued orphan tasks.
- Added retrieval receipts shared by HTTP/MCP and runner calls. Existing direct MCP context tools and automatic PLAY feedback were tested against Ember Video without Git or media execution.
- Includes the documented source-synthesis experiments, scoped shutdown tools and their known limitations. Local-only semantic acceptance remains unsuccessful; shipping the supervised path does not claim otherwise.
- Current acceptance and exact limits: docs/MAPPING_ACCEPTANCE-2026-11-07.md. Earlier dated development checkpoints below retain their contemporaneous failures/pending states; the acceptance document identifies the final tested mapping state. Full original product/UI/Guardian plan is not complete.
- Release metadata requires the next normal service restart; publication is not deployment. New MCP convenience wrappers can remain unavailable in a cached client catalog; existing context tools were the live-tested route.

# 0.14.1 — 2026-11-07

PLAY conversation recovery and directed execution:

- Restore the exact remote conversation linked to the local chat after a missing tab, load failure or service restart. A different visible browser tab cannot silently move the listener.
- Persist each chat's message cursor, objective, action IDs and pending-send state. Stop/resume continues the same session without duplicate connection instructions; a new chat is linked after its first observed send creates a conversation URL.
- Execute the director's current step within the overall human authorization, returning observed evidence before accepting the next step. PLAY supports an explicit execution mode, including code.
- Avoid blocking a feedback status notification behind an active model inference lock. Known conversation-load failures have bounded retries and preserve uncertain sends.
- Validation: 64 focused bridge/transcript/protocol tests passed. Real Web PLAY with Qwen3.5:4b completed two separately directed read_file steps; ChatGPT received both tool results, issued the second step and reviewed the matching versions. Restart and UI stop/resume preserved the original chat and action/message cursors. The earlier overbroad execution trial failed and is retained in the audit.
- Scope: verified in the isolated running app on port 18984. This is not public MCP deployment, autonomous Ember semantic acceptance or a guarantee for every website/model. These changes are native Hub code; no additional APC source was copied.

# 0.14.0 — 2026-11-07

Shared native-editor workflow: observed New-tab control, asynchronous tab-creation verification, blank-document guard, paced Unicode typing, real newline keys, exact UIA readback and fresh screenshot. Exact-name controls and selected-tab context preservation reduce wrong-target actions. Repeated unchanged physical input is blocked. Region capture and background-window fallback are included; arbitrary locked desktop GUI operation is NOT verified.

Live acceptance 09adc2beab4c447194821c52472bdfa5: three Hebrew jokes, text_verified true, screenshot visually inspected, two tool calls, 16.89 seconds. 20 focused tests passed. Not validated across all applications. Earlier development failures remain recorded below.

## Development history included in 0.15.0 (chronological checkpoints)

- Directed execution: PLAY and MCP guidance now accept an exact, revision/hash-fenced candidate patch. The normal task runner applies the supplied file contents and returns a diff without model inference or another autonomous discovery pass. Stale content is rejected without a retry. Director review, tests and activation remain separate steps. Native Hub implementation; no additional APC source reused. Validation: 113 focused Engine/guidance/bridge/protocol tests passed; 15 guidance tests passed after the additional parser/replay regression. Live transport and production activation remain pending.

- Fast project maps now expose measured parser counts, symbol count and syntax-error coverage, with explicit exclusions and limits. Supervised development assigns evidence selection and judgment to the director from the start; exact patches bypass local-model rewriting. No additional APC code reused.

- Source synthesis now drops an unverified previous draft before source evidence, reports budget-omitted source locations when they fit, and prioritizes source over those hints. Shared synthesis instructions distinguish navigation/user actions from automatic orchestration and asynchronous job creation from completion. Native Hub change; no additional APC reuse.

- Native fast-index recovery: conservatively interpret finite boolean rejection predicates in straight-line after validators without executing project code; unsupported predicates remain unmeasured. Preserve complete indexed request classes inside partial excerpts. Exact indexed paths in a read-only question now seed focused reads and retain the question's requested output rather than forcing broad architecture synthesis. Source compaction drops derived metadata before original source lines. APC baseline unchanged. Focused checks: 26 source/model-context tests and four navigation/synthesis tests passed. A single Qwen 4B adapter trial scored 12/12 against the existing independent Pydantic oracle in 9.78s without GPT; whole-runner acceptance remains pending.

- Directed source synthesis assembles paged reads only within one source version and honors a requested SHA256. Incomplete or conflicting ranges are listed as missing instead of silently selecting an older complete excerpt. Three focused regressions passed in 0.64s. Native Hub code, no new APC imports; production activation is not claimed.

- PLAY source review now retains prior observed source excerpts when a correction performs no new reads. Screenshots and effect reports remain limited to the current attempt. Native Hub fix; no additional APC reuse. 66 bridge/source-feedback/visual-recovery tests passed in 12.58s. Replay of actual Engine revision 84 recovered seven delivered excerpts (14 explicitly omitted) where the previous current-attempt filter delivered none. Live transport/deployment remain unverified.

- A read-only investigation resumed under director guidance now synthesizes only the current step and requested source ranges. The overall objective remains authorization context; the autonomous broad-plan prompt no longer replaces a narrow correction. Implementation tasks and APC mode are not switched into this diagnostic synthesis path. 50 source/context tests passed16.23s; real same-task run returned the requested JSON shape but still failed semantic review. No production deployment or new APC reuse.

- Python measured flow now records direct string-key reads with source lines and branch conditions, separately from default-bearing method calls. These syntax facts do not assert that a field is a mandatory user input. Native Hub improvement, no new APC reuse. 49 source-contract/context-mode tests passed in 16.82s; semantic runner verification remains pending.

- Staged source-extraction diagnostics now partition source ranges instead of silently dropping trailing files under the context budget. Oversized individual lines report an explicit failure. Engine supports an opt-in Ollama JSON output schema, separately fingerprinted in metrics; ordinary tool calls are unchanged. Exact quotations are verified independently, while interpretation remains unverified. Native Hub work, no new APC reuse. 48 focused tests passed (28.40s); live diagnostic and runner integration remain incomplete.

- 2026-11-07: Fast source-flow extraction now recovers complete indexed Python units inside otherwise unparseable partial excerpts. It preserves source coordinates, excludes cut-off units, marks incomplete enclosing context, and reuses the observed facts in synthesis. 48 source/context checks passed; actual Ember expansions recovered 56 and 60 flow facts from previously unparseable ranges. No semantic runner success, deployment, or additional APC reuse claimed.

- 2026-11-07: Added syntax-derived Python flow facts (calls, positional/keyword inputs, assigned outputs, returns and if/else conditions) to fast source expansion and synthesis evidence. Facts retain line coordinates, parse/omission status, and never assert runtime feasibility or type compatibility. Derived flow is dropped before original source when input budget is tight. Native Hub implementation; no new APC reuse. Initial 56 source/context checks passed; standalone real-source extraction observed text encoding and image conditioning. End-to-end reasoning improvement remains unverified.

- 2026-11-07: Added MCP `task_request_changes` to resume the same reviewed task through the existing revision-fenced HTTP review route. The shared director contract now distinguishes recording guidance from restarting execution. Corrections cannot resume uncertain pending actions. 48 API/guidance/answer/protocol tests passed, including MCP wrapper to HTTP, preserved goal/tool scope, stale replay and uncertain-effect rejection. Public connector does not yet expose the new tool; no live public acceptance claimed. Native Hub change, no additional APC reuse.

- 2026-11-07: Expose the executor answer separately from runtime status in HTTP/MCP task results and PLAY feedback. Preserve original text; parse only complete JSON or a single complete JSON fence, rejecting duplicate keys/nonfinite constants. Syntax parsing never grants semantic approval. Hide old answers during resumed execution or after later messages. Native Hub code, no APC reuse. Thirty focused tests passed; stored real Engine correction scored 12/12 cases. Automatic transport/deployment remains unverified.

- 2026-11-07: Shared PLAY/MCP director instructions require the external supervisor to interpret the original user request, preserve it as evidence, and formulate English executor steps without changing constraints or literal identifiers. Local self-translation is explicitly not independent feedback. Native Hub change, no additional APC reuse. Focused protocol/guidance/evidence tests: 18 passed; live normalization round-trip and production activation not yet verified.

- Recovery implementation resumed: preserve directed context calls instead of substituting autonomous navigation; record model finish reasons and prepared-packet fingerprints/counts. 95 focused checks passed before packet telemetry; real directed investigation still failed semantic acceptance. Not deployed; no additional APC code reused.

- 2026-11-07: Documented a preservation-first local-model recovery plan after reviewing code, historical acceptance evidence, current hardware and primary-source documentation. Implementation is paused at the user's request. The preceding focused test run passed 94 checks in 43.13 seconds; the latest real directed-source trial still failed semantic acceptance. No new inference, service restart, deployment or publication was performed during this audit. No additional APC code was copied. See docs/LOCAL_MODEL_RECOVERY_PLAN-2026-11-07.md.


- Read-only source investigations retain the focused source-tool catalog and recent search/relationship results after requesting additional evidence. Previously a tool call could return the next step to the general workflow or omit its navigation result from the next draft. Contract comparison now forbids silently adding user inputs to fit an existing API. 67 context/core checks passed; independent acceptance still pending.

- Source correction now receives its previous draft explicitly marked unverified alongside the critique and observed code, avoiding loss of the proposal being corrected. Invalid reviewer output is retained as bounded diagnostic evidence, and non-object JSON is rejected. Map refresh waits for the queued index result instead of showing stale counts until reopened. 67 context/core checks passed; real independent semantic acceptance remains pending.

- Native fast source discovery now includes a compact filename tree and prioritizes actual source evidence when budgeting navigation, tool schemas and nested JSON. Drafts retain read-only source tools for missing evidence. Map summaries display readable cache/change counts. 34 focused context checks passed; real small-model semantic acceptance remains in progress. No additional APC code copied. — 2026-11-07

- a read-only draft that gains named-source evidence or fails local review now receives a focused revision pass rather than requiring another six new source ranges. Source evidence remains authoritative; feedback is explicitly a hypothesis. Drafts are length-bounded and instructed to omit guessed runtime paths, ports and installation state. Explicit implementation requests retain their normal tool loop. Source tools tolerate redundant ref/path only when both identify the same indexed file, and still reject stale content hashes.

- Explicit read-only source investigations can alternate bounded evidence gathering with a focused draft synthesis pass with read-only source tools, retaining the original objective and observed source ranges. Drafts still pass through actual source grounding and review; the stage is not completion evidence or a shortcut for implementation requests. The model's analysis-only classification alone cannot enable this path without an explicit read-only request marker. 63 context/core checks passed; actual small-model acceptance pending.

- Content hashes now reuse source analysis despite timestamp-only changes and across identical-content renames. Syntax-error results carry the parser version and are cached until content or parser changes, avoiding repeated failed AST work. File bytes are still hashed to detect edits with preserved timestamps; moved paths update the search map. Direct Ember repeat scan: 310 unchanged, zero parsed files, 0.53 seconds. No extra APC code was copied.
- A new conversation's first request is no longer described as prior project evidence, and history-retrieval guidance is included only when prior turns, notes or anchors exist. History tools remain available; existing conversations retain their memory behavior. Actual repeated-history failures are retained in the acceptance audit.

- Source-navigation planning now receives the project instructions/architecture excerpts already read by the agent and the measured entrypoint candidates, rather than selecting generic search words from the user request alone. No inferred project facts are injected; existing context budgets apply. Native fast-mode workflow, not APC reuse.

- Fast source search orders implementation filename matches by distinct matched query concepts, then filename-term rarity, retaining other hits. A generic worker no longer receives the same filename priority as a worker matching the requested feature too. APC baseline ranking is unchanged. Fixture and direct Ember lookup passed; new end-to-end acceptance remains pending.
- Task runners recheck persisted pause/cancel state after inference and before dispatch, preventing an external controller's cancellation from being overwritten by a later model response. Two cross-store control regressions passed. Already executing tools are not undone by this guard.

- Repeated source searches remain anchored to actual search hits rather than recursively treating dependency lists as new search roots. Match-centered reads check a bounded unread source prefix before following dependencies, so request schemas are not silently skipped. Rejected drafts remain in the model-event audit but are withheld from subsequent inference context to avoid reinforcing incorrect assertions. 59 focused context/core checks passed in 31.27 seconds; fresh actual-agent acceptance pending.
- Before reviewing a source-based answer, unread filenames mentioned in the draft are resolved by exact indexed matches and read through logged agent tools. Frontend files also expose same-directory, same-component implementation candidates, explicitly marked as filename heuristics. Review prioritizes both full paths and basenames and receives an inventory of files actually read; partial excerpts do not establish file absence. Native Hub work, separate from APC. Actual trial 24 verified discovery/read of a previously omitted file, but its semantic answer was still rejected in independent QA.
- Fast concept search ranks matching implementation filenames ahead of generic project prose while retaining alternative matches. Feature analysis now explicitly compares requested inputs/outputs with source validation and worker requirements; local review prioritizes that contract over speculative absence claims from partial excerpts. Native Hub changes, not additional APC code. Full regression: 400 passed in 112.59 seconds before the final contract-guidance edit; autonomous understanding acceptance remains pending.
- Exact source-call/decorator searches prioritize literal matches before token fallback, preventing an observed route lookup from drifting to unrelated files containing the same words. 26 focused checks passed; direct Ember lookup located the requested route at its actual source line. This adapter check is not autonomous agent acceptance.
- Strong implementation-filename leads are no longer excluded by an additional descriptive query term. Initial source navigation reserves reads for later search concepts instead of spending the entire startup allowance on the first concept and its dependencies. 27 focused checks passed. Actual Coder trials remain unaccepted; local review still needs stronger evidence grounding.
- Fast lookup prioritizes explicit indexed filenames and measured AST definitions; named-function navigation opens the definition even beyond the first symbol page. Repeated broad searches trace an already-read implementation's dependencies before walking incidental matches. These native Hub corrections preserve the APC baseline policy.
- Unknown compound identifiers can locate source files by matching multiple name components instead of falling back only to generic words such as endpoint/handler. Results explicitly distinguish navigation leads from verified symbol definitions.
- Fast Python extraction resolves existing module candidates in `from package import module` and relative imports, including reverse links. Concrete modules precede package markers in related results; the versioned fast extractor refreshes its cache without rewriting APC baseline metadata.
- Fast task startup now grounds model-selected search concepts in actual tool results: focused source reads plus an implementation relationship and relevant test when available. All calls use the existing runner/action log; no generated summary is substituted for source, no project-specific file list is embedded, and later exploration remains available.

- Removed the separate 300 KB generic text-read rejection using streaming paged reads with change detection. Source review no longer cuts a function body at 2,200 characters while labeling it as a complete range.

- Source investigation merges delivered line intervals before advancing, preventing pagination cycles. Fast searches prefer all-term file matches across chunks with partial fallback; APC search policy remains unchanged. Mutable inference progress follows stable history to avoid invalidating its prefix every turn.

- Fast source tools accept exact indexed relative paths with live hash verification. Removed inferred intermediate summaries after a live trial invented absence of uninspected code; retained measured excerpts instead. Final answers receive a bounded local source consistency review, explicitly not independent QA.

- Removed the 1 MB source-file exclusion: streaming text chunks, unique-file search results and paged hash-verified reads. Ember comparison now includes all 310 eligible text/source files, with matching hashes and 1,689 Python symbols; a >4 MB tail-search regression passed. APC metadata import remains a separate bounded format.
- Fast investigation receives a focused coding instruction packet, observed match line numbers and preserved read evidence; reworded search loops advance to observed source. The map prioritizes instructions, manifests and possible entrypoints (explicitly heuristic). UI refresh now reopens the map and supports continuing source pages.

- Added selectable source-first exploration (`fast`) alongside the preserved partial APC-derived baseline. Separate caches and mode-bound refs; shared safe readers, one existing indexing queue, per-project serialized operations, UI/local/HTTP/MCP settings, paged capsules and reverse Python import candidates. Native Hub workflow, not copied APC implementation.
- Fast code-task bootstrap reads current project instructions from source. Model context retains bounded source excerpts and repeated-range counts to reduce repeated exploration. End-to-end effectiveness remains under measured acceptance; the first Ember run timed out while rereading source and is retained as a failed trial.


- PLAY associates replies with the preceding rendered user message before falling back to a turn key. ChatGPT can group consecutive status/result messages under the status turn key; this previously left delivered results waiting indefinitely. Live isolated delivery, answer ingestion and return to listening verified. Native Hub change, not APC-derived; not deployed to production.

- Browser-frame observation can run while PLAY awaits a reply (input remains blocked); bounded idle-page refresh also runs while waiting for a reply, preserving active generation and unsent drafts. 35 focused bridge/access tests passed8.44s. Native Hub changes, not APC-derived.

- PLAY submit uses keyboard activation of the observed enabled button instead of a synthetic JavaScript click. Live Qt testing found the latter could leave the result in the composer; receipt verification still prevents false delivery claims. 32 bridge tests passed7.70s; new live automatic delivery pending.

- Native Hub PLAY repairs: explicit existing-tab picker; bounded desktop tool catalog with on-demand groups; negated tab-close instructions no longer demand closure; wait for delayed submit controls; reconcile confirmed outbound receipts after generic transport failures and return consumed replies to idle without replay. These changes reuse no APC code. Isolated live acceptance remains in progress.

PLAY protocol v2 explicitly routes local-agent requests through reply JSON rather than an installed MCP connector, which may target another instance. Live acceptance exposed that cross-transport ambiguity; revised protocol live acceptance is pending.


- Empty PLAY conversations now anchor incoming requests to the confirmed bootstrap receipt. Recovery uses that receipt only when no human cursor exists; missing established cursors remain blocked against historical replay. Added first-request regression;28 bridge/access tests passed5.52s.

- Human browser controls now serialize behind idle PLAY observations instead of reporting a false active-task conflict. An actual task or response handoff still blocks input, including when it starts during the wait. Shared frame/input/tab endpoints use one guard. Native Hub implementation, no APC code copied.

- PLAY draft archive now verifies clearing and, only if the same archived text remains unchanged, uses a targeted select/delete fallback for Qt background editors. Status notifications render inside open dialogs. Native Hub implementation; no APC code copied. Live archive clearing passed; rich-text restoration adds blank lines and remains explicitly unverified.

- Repaired native embedded-browser chrome: paint the custom widget background, remove inherited dark desktop styling, use compact accessible navigation controls, retain login transfer/extensions in an overflow menu, and elide long tab titles. The account/model footer now uses a stable grid and full-name tooltip instead of wrapping model names one letter per line.
- Serialized browser viewer controls with frame capture; tab selection waits for the current capture. Failed mutations are not automatically replayed. ChatGPT connection probes detect a visible login requirement and persist that observation during status polling without clearing uncertain outbound work.
- Validation: 58 focused tests passed in 16.51s; JavaScript syntax and Python compilation passed. Offline native Qt rendering passed at widths 480/820; actual IAB checked account layout at width 700, tab switching and persisted login-required feedback. Production was not restarted; signed-in automatic PLAY acceptance remains pending. Native Hub fixes, not copied APC bridge code.

- Added bounded same-model source-only extraction and answer review for historical claims, exact citation validation and logged review attempts. Pure history-reading tasks use a separately source-derived answer after review rather than carrying forward an unsupported draft. This is local verification, not remote GPT and not independent proof; initial review trials failed semantic validation and are retained. Added PLAY/MCP linked-conversation requirements to the active plan, not claimed implemented.

- Conversation history now includes indexed token candidates from original user requests alongside literal matches, with explicit match types and source roles. This finds unanchored decisions when a phrase differs and keeps chronological pagination stable even when later questions match exactly. Existing requests migrate once; triggers track changes. Real Engine retrieval succeeded but whole-answer reviews failed attribution/ordering; not complete semantic acceptance.38 fixtures passed27.47s before role labels;20 conversation/context fixtures passed17.33s afterward.

- Recent assistant replies now enter follow-up context as source-identified historical reports, explicitly not verified current state. Original user requests/replies remain unchanged in storage. Real1,000-turn anchored recall e passed independent whole-answer review in12.14s; unanchored paraphrase test still failed29.11s. Schema errors no longer instruct window focus for non-visual tools. This is native Hub continuity work, not APC-derived.

- Added SQLite FTS5 selection of source-bound decisions for the current request, including linked corrections in either direction and source-change checks. The Engine receives bounded original records automatically and logs their IDs/hashes; all history remains retained. Existing anchors migrate once; triggers maintain the index. Native Hub implementation, not an APC port. Real Engine recall over1,000 synthetic turns/26 anchors passed in11.30s after two retained failures.47 focused fixtures passed27.29s; public connector and broader semantic coverage remain unverified.

- Conversation result compaction now preserves whole source records and moves pagination cursors to the last retained record, preventing skipped history/decision/feedback entries. Anchor and feedback pages expose record cursors. Added real Engine long-history acceptance with 1,000 synthetic turns and 26 anchors: both initial and retrieval-guidance trials failed semantic recall; failure evidence retained, not a completion claim.

- Memory feedback now rejects non-boolean context/enable flags in the shared service, preventing strings such as `"false"` from becoming confirmation or enabling remote review. Rejected replies remain pending and preserve source history. Validation: 17 memory-review tests and 20 API/MCP-wait tests passed; production activation and automatic public-connector acceptance remain pending.

- Added revision/epoch fenced director guidance with required-tool evidence, candidate review UI and strict legacy tool-envelope normalization. Initial model omissions remain documented; full-plan QA/release pending.

- Development candidate testing now records revision-bound output, timeout and source verification; candidate diffs and shared HTTP/MCP endpoints added. Real agent fixture repair passed; public deployment and full QA/QC pending.

- Development prototype: APC-inspired candidate source separation, hash/revision checked staging, typed patch contracts and task-bound events. Three fixture tests pass; not yet exposed or activated as a complete development workflow.

- Development: pinned required project constraints, content-checked refresh, missing-root protection, local indexing tools and readable context UI with background settings. See implementation ledger for fixture and real Engine evidence; UI/public connector acceptance and activation pending.

- Index queue development fix: background settings no longer enqueue refreshes; generation tracking preserves refresh requests arriving during active scans. Shutdown waits for the owned scan thread before returning its job to the queue. 11 isolated context/indexing tests passed; production and live-client acceptance pending.


- Reconciled the transferred MellowCodex plan against the original Ember Table-titled chat, pinned APC sources, backup hashes and full historical action evidence. Section 15 records reproduced indexing/context gaps and implementation gates; the larger plan remains incomplete.
- Completed English/Hebrew/Russian descriptions for project_index, project_index_status and project_index_settings, fixing a KeyError during MCP registration. Before: 35 passed, 1 failed; after: 36 focused tests passed and isolated gateway import succeeded. No production restart, public connector verification or release performed.

- In development: APC-inspired project indexing/search, persistent multilingual annotations, source handles and recovery context, shared HTTP/MCP/task tools and project UI. See `docs/DEVELOPMENT_IMPLEMENTATION_STATUS.md` for evidence and incomplete acceptance; not yet deployed.

- Document OCR: optional focused crops, thorough recognition with alternative word candidates, slanted-row reconstruction, and source pixels returned to the local model. These remain under acceptance testing.
- Model context retains longer OCR text and artifact references without duplicating raw transcription; image budgets count each image. Read-only access to the current task artifacts allows retrieval of full text.
- Actual Qwen acceptance remains incomplete: a 44.2-second run produced readable clauses with a remaining letter error; the latest two-recognizer run repeated crops and timed out at 180 seconds. No ChatGPT feedback was used.
- Separate acceptance targets remain document transcription and visual action verification in live applications. Live locked-session GUI operation is not established by document OCR.

## 0.13.4 — 2026-11-07

- Shared task status now exposes background replanning to UI and MCP; deferred desktop operations are labeled deferred rather than returned.
- Added background OCR acceptance harness: injected first desktop observation/failure, then real Qwen and real file OCR. This is controlled failure testing, not a real Windows lock test.
- Live hub and MCP were observed at 0.10.5 before activation attempt. Do not equate source version with deployed version.

## 0.13.3 — 2026-11-06

- DesktopUnavailable now permits one background replanning turn before waiting for the desktop, instead of immediately blocking the entire task. Unexecuted calls are identified; physical input is not replayed automatically.
- Shared runner and MCP instructions distinguish existing-image OCR/file analysis from physical desktop capture and missing attachments. No lock bypass or universal locked-session GUI support is claimed.
- Added a mocked desktop-isolation OCR regression. Live locked-session acceptance and service activation remain unverified.

## 0.13.2 — 2026-11-06

- Recorded mandatory natural-language MCP configuration parity in AGENTS.md and README: shared persistence/validation, readable settings, and honest activation status for future changes.
- Source inspection confirms OCR/compression and optional ChatGPT feedback are exposed by screenshot_settings and visual_feedback_settings. Documentation-only update; no live MCP invocation or deployment performed.


## 0.13.1 — 2026-11-06

- Successful image_ocr calls now attach the original image through the configured local image transport to the next model turn. OCR remains supplementary, untrusted evidence. This applies to all supported local models and workspace images.
- Added scripts/ocr_agent_acceptance.py for real local task-runner document acceptance, retaining actions/results in an isolated persistent store.
- Actual Qwen 3.5 4B test with OCR on and ChatGPT feedback off: 23.39 seconds after image delivery fix (20.58 seconds before). Recognized a rental agreement but retained character and reading-order errors in clauses 16–17; full transcription accuracy did NOT pass.
- Running service observed at 0.10.5; this acceptance used the updated on-disk engine, not that older service.

## 0.10.3 — 2026-11-06

- Normal launcher detects outdated background services even without elevation and requests Windows administrator approval automatically. Cancellation stops startup with an explicit error instead of silently using stale services. Active tasks still block replacement.
- Live activation remains pending; ChatGPT cannot approve Windows UAC.

# 0.7.0 — 2026-11-06

- Generic desktop shortcut creation/inspection with target readback, idempotency and conflicting-target protection.
- Runtime identity/launcher discovery prevents guessing an agent process name. Shared PowerShell guidance corrects CommandLine inspection and empty-output inference.

# 0.6.0 — 2026-11-06

- Added global activity panel for remote and local tasks, recent outcomes, chat navigation and diagnostic details.
- Added MCP stage notifications during submit wait; notification failure does not fail execution. Client rendering and continued polling remain client-dependent.
- VS Code task investigation: initial shell timeout; follow-up used a username as command/process name and empty outputs, so it did not establish installation availability. No VS Code configuration changed by this fix.

# היסטוריית גרסאות — Local Agent Hub

כל תיקון, עדכון ושדרוג נרשמים כאן. הגרסאות מתייחסות לקוד; זמני בדיקות הם תוצאות שנמדדו ואינם התחייבות לביצועים. העבודה שקדמה להתחלת היומן אוגדה ב־0.3.0 לפי הקוד והראיות הקיימים, ללא המצאת היסטוריית שחרורים.

## 0.5.2 — 2026-11-06

- Added browser_close_tabs: validates exact observed tab IDs, requests native Qt closure, then re-enumerates targets to verify which actually closed. Does not accept unsaved-work dialogs. Keeps one blank start tab after all pages close.
- Native close buttons use RequestClose and windowCloseRequested rather than silently discarding pages.
- Added a model-independent completion gate for explicit Hebrew/English tab-close requests: a tab inventory alone cannot pass; bounded correction attempts end with a clear incomplete status if no verified closure exists.
- User requested final acceptance in their specific ChatGPT conversation. Codex internal-browser control failed before page access (MXC sandbox), so that acceptance is pending and no live user tabs were closed by the developer.

## 0.5.1 — 2026-11-06

- Bounded idle ChatGPT browser observation to 15 seconds (DOM reads to 8 seconds), releasing the shared runner lock on timeout. Queued engine work takes priority over idle listener polling.
- MCP submission waits up to 20 seconds for short tasks and returns actual state, evidence and explicit continuation instructions. Longer tasks still require get_task polling; ChatGPT response behavior is not guaranteed by the server.
- Added a process-lifetime desktop profile lock to prevent simultaneous launches from creating competing Qt browsers; duplicate launches request the existing window.
- Validation and remaining limitations are recorded in VALIDATION.md.

## 0.5.0 — 2026-11-06

- נוסף שער MCP מאומת ב־OAuth מעל אותו מנוע מקומי ושיחות מתמשכות: שבעה כלים לפרויקטים/שיחות, שליחת משימות, מצב ואבחון, עצירה וקבצים. קריאה חוזרת עם אותו request_id מחזירה את אותה משימה.
- חיבור יוצא אוטומטי ב־SSH אל שרת הגשר הקיים, עם מפתח שרת מוצמד, משתמש ומפתח נפרדים ופורט 18897. HTTPS בכתובת agent.178-128-45-70.sslip.io. קובצי תצורת Ember נבדקו ונשארו זהים.
- אישור חיבור מתוך הגדרות הסוכן, PKCE, הרשאות ניתנות לביטול, רענון אסימונים וקישורי הורדה חתומים לעשר דקות. מפתחות והרשאות נשמרים מחוץ למאגר; סיסמת root אינה נשמרת.
- התאמה ל־MCP SDK 2.3.0 המותקן, כולל ניהול חיי שרת HTTP. המנהרה ושער MCP מופעלים בפיקוח Hub עם בדיקות בריאות וניסיון חיבור מחדש; כיבוי רגיל מפסיק את תהליכי החיבור שלו.
- העברת פורט Hub מ־8765 ל־8876 כדי לאפשר הפעלה לצד Ember Table. עודכנו ההפעלה, ממשק Windows, מקורות מורשים, קוד התוסף האופציונלי וסקריפטי הבדיקות.
- נוספה תצוגת מצב חיבור ובקשות הרשאה בהגדרות, עם רענון אוטומטי כאשר החלון פתוח. בקשה שפגה או טופלה כבר מחזירה שגיאה מפורשת.
- בדיקות: 141 בדיקות Python, תחביר JavaScript ובדיקת לוגיקת התוסף עברו. קבלת משימה אמיתית דרך הגשר: 0.344 שניות; הסוכן ביצע list_files והחזיר תוצאה בתוך 5.33 שניות, ושמר סבב יחיד גם אחרי שליחה כפולה. הורדת קובץ בדיקה אומתה בבייטים; הרשאת הבדיקה בוטלה ונענתה ב־401. מנהרת SSH הוקמה מחדש בתוך 6.75 שניות לאחר עצירה מכוונת.
- הממשק נבדק בצילום Qt מקומי. חיבור בפועל לחשבון ChatGPT של המשתמש, בדיקה מהטלפון ואתחול Windows לא בוצעו. בדיקת הגשר אינה אימות מחדש של כל פעולות השליטה במחשב או של מנגנון ההאזנה בדפדפן.

## 0.4.0 — 2026-11-06

- בחירת לשונית רקע מאמתת את גודל אזור התצוגה של הלשונית שנבחרה ומתקנת גודל אפס באמצעות הפעלת דף Qt וגודל תצוגה תקין, בלי הצגת חלון. לאחר בחירת קובץ ל־ChatGPT הגודל נבדק שוב לפני מילוי ההודעה, בלי להעלות שוב את הקובץ.
- מסירת מסמכים דורשת כרטיס קובץ תואם בהודעה החדשה, כולל שינוי שם אוטומטי עם מספר כפילות. צירוף מעורב דורש גם טעינה תקינה של התמונות. האימות אינו מוכיח תקינות תוכן הקובץ המרוחק.
- תגובת משוב שהגיעה לאחר שמטרת המשימה נוקתה נשמרת ומחזירה את המאזין למצב האזנה; אינה משאירה אותו תקוע בהמתנה לתשובה ואינה מעניקה סמכות לפעולה חדשה.
- בקשה ששוחזרה בתור לאחר רענון, ותשובתה כבר טופלה, יוצאת מהתור ללא ביצוע חוזר. כך הודעה ישנה אינה חוסמת בקשות חדשות.

- תצפית הדפדפן מסננת יעדי לחיצה מחוץ לאזור הגלוי ומחזירה קישורי תוכן נפרדים לניווט. בדיקת DOM משחזרת את הכשל של קישור ב־x=1140 בחלון ברוחב 715.

- הקשר inference מצמצם תוצאות כלים בלי לשנות את היומן, שומר מטרה וקבוצות כלים שלמות ומחזיר שגיאה מפורשת אם תקציב ההקשר קטן מדי. בריצת הקבלה נמצא הקשר של 182,278 תווים; לאחר התיקון הסוכן התקדם לבחירת קישור במקום תיאור האתר.
- הפעלת פקד DOM פנימי מחליפה המתנה ליציבות אנימציה בלשונית רקע, עם בדיקת פקד גלוי/זמין/לא מכוסה. כשל צילום לאחר הפעולה אינו מוחק את העובדה שנשלח קלט.
- מלאי טאבים ומעבר ביניהם אינם תלויים בתצפית על הטאב הנוכחי, כדי שטאב שקרס לא יחסום מעבר לטאב תקין.

- חידוש מפורש של משימת handoff שומר את אותה משימה ושיחה; טיוטה לא מוכרעת חוסמת חידוש, ללא שליחת בקשה כפולה.
- ניווט נבדק מול כתובות מהבקשה וקישורים שנצפו בפועל; כתובות כתבה או התחברות מומצאות נדחות. חידוש אחרי כשל בדפדפן חוזר למטרה המקורית ולתצפית חדשה.
- בקשת יצירת PDF/DOCX/XLSX אינה מסתיימת על סמך תיאור מסך בלבד: נדרש קובץ מכלי קבצים שנפתח בהצלחה. זו בדיקת מבנה, לא הוכחה לתוכן מלא או לאיכות חזותית.
- צילום ראיה מצורף להקשר המשימה ואינו הופך לבקשה חדשה לתיאור תמונה. בקשת צילום והחזרה נשארת חד־פעמית.
- התאוששות renderer ממתינה למוכנות המסמך אחרי אישור הרענון; ניסיון שני משתמש ברענון Qt מקורי באותה לשונית. מספר הניסיונות נשאר מוגבל.
- קבלת בקשות ל־ChatGPT נשמרת עד קבלה מוצלחת לתור. עומס אינו צורך בקשה; הוצאה לפועל מתחילה לפני ניסיון שליחת אישור מרוחק. מזהה פעולה כפול או מגבלת צעדים עוצרים את הבקשה הנוכחית ומאפשרים המשך האזנה.
- דיווח התקדמות ושגיאות מתוך מצב המשימה והאירועים, כולל API אבחון; כשל משימה אינו משבית את המאזין. בקשה חדשה מבודדת ממשימה קודמת עם פעולה לא מוכרעת, בלי לשחזר אותה.
- סגירת Explorer מסננת חלונות תיקייה בלבד, ואינה סוגרת את מעטפת שולחן העבודה. כשל צילום לאחר קלט אינו מוחק את תוצאת הקלט שכבר נשלח.
- התאוששות דפדפן באותה לשונית: זיהוי renderer שקרס גם כשהלשונית חסרה ב־Playwright, עד שתי טעינות מחדש ב־120 שניות. אין שחזור אוטומטי של פעולות בעלות השפעה. נוספו חילוץ DOM והרצת סקריפט מותנית בתצפית טרייה.
- יצוא PDF דרך מנוע Qt המקורי ויצוא כתבה קריאה מתוך DOM. ברירת המחדל לכתבה היא טקסט וכותרת ללא פרסומות, תמונות או וידאו; הדפסת האתר המלאה עשויה לכלול שכבות פרסום ודורשת בדיקה.
- כלי קריאה ועריכה ל־PDF/DOCX/XLSX, תמיכה בסיסית בעברית ובכיווניות, ושמירת מקור. אין הבטחה לעריכה מלאה של כל פריסה, OCR או חישוב נוסחאות Excel.
- הרחבות מקומיות עם גרסה, בדיקה לפני הפעלה ואימות hash; התקנת תלויות בסביבה נפרדת. נוספה בחירת מודל תכנות נפרד מתוך המודלים המותקנים. לא הורד מודל חדש במסגרת העדכון.
- שליחה ל־ChatGPT מפעילה את פקד השליחה שנצפה, ללא המתנת יציבות עכבר בלשונית רקע; אין שליחה חוזרת אוטומטית כשלא ידוע אם ההודעה נשלחה.
- כללי תחזוקה מחייבים ביצוע קבלה באמצעות הסוכן עצמו. תוצר בדיקת מפתח אינו נחשב השלמת משימת משתמש.
- אימות: 136 בדיקות מלאות עברו ב־23.05 שניות. הסוכן עצמו בחר כתבה, יצר PDF בן שלושה עמודים, שמר בפרויקט ומסר לשיחה. כרטיס הקובץ נצפה ו־ChatGPT אישר קבלה. הבדיקה החזותית המקומית בוצעה בידי המפתח; המסמך כולל גם פרסומות. פרטי ההתערבות לתיקון המסירה והמגבלות ב־VALIDATION.md.

## 0.3.1 — 2026-11-06

- תיקון מאזין: התאפסות מספור ChatGPT אחרי רענון אינה חוסמת בקשות חדשות שנשמרו בהיסטוריה. שימוש בעוגן הבקשה האנושית האחרונה כשמשוב הסוכן אינו מוצג.
- סנכרון מהנייד: רענון מוגן של השיחה הפנויה לאחר 30 שניות ללא שינוי, ללא שליחה חוזרת או איפוס ההיסטוריה.
- הצגת המתנה לסנכרון כאשר חסר עוגן מזוהה, במקום לדווח שהסוכן מאזין כרגיל.
- תיקון שליחת קבצים: אחרי כשל בכלי file_share/capture_screenshot, אמירה כמו "אנסה שוב" אינה מסיימת את המשימה. נדרשת קריאת כלי מתקנת; לאחר שני ניסיונות הנחיה ללא תיקון המשימה מסומנת חסומה. הובהרו ההבדלים בין מזהה קובץ, מזהה משימה ונתיב.
- מסירת תמונות: אישור טקסט אינו מספיק; נבדקת תמונה מצורפת טעונה עם ממדים חיוביים בהודעה שנשלחה. כשאין שדה העלאה מתאים, לא נשלחת הודעה ללא הקובץ.
- הנחיית משוב ל־ChatGPT מפנה לקובץ המצורף המקורי ואוסרת המצאת קישור sandbox מנתיב מקומי. אין הבטחה ש־ChatGPT תמיד יציית להנחיה.
- רענון סנכרון אינו מופעל כשחלון דו־שיח או תפריט מוצגים.
- בדיקות: 101 בדיקות Python עברו ב־19.07 שניות; תחביר JavaScript נבדק. בבדיקה חיה בוצע צילום אחד ונמסר PNG אחד בגודל 1792×1120. התמונה המקורית נפתחה במציג ChatGPT ללא שגיאת טעינה. בקשת צילום נוספת שהמשתמש הזין לשיחה בוצעה ונמסרה גם היא; מקור המכשיר לא נבדק.
- זמן שנמדד בבדיקה החיה: כ־12.48 שניות מיצירת משימת הסוכן למסירה, וכ־24.82 שניות משליחת בקשת הבדיקה. אלו מדידות נקודתיות בלבד.
- מגבלה: ChatGPT עדיין עשוי לייצר קישור הורדה נוסף שאינו תקין. האימות מתייחס לתמונה המקורית המצורפת להודעת הסוכן; הורדה בטלפון עצמו לא נבדקה. השירות הפעיל עודכן לגרסה זו ללא סגירת הדפדפן או מחיקת ההתחברות.

## 0.3.0 — 2026-11-06

### נוספו ושודרגו

- חלון Windows עצמאי ומגש מערכת, דפדפן Qt WebEngine אמיתי עם לשוניות, ניווט ופרופיל קבוע; הפרדה בין הדפדפן המובנה לבין יישום Windows שהמשתמש ביקש במפורש.
- שמירת cookies, נתוני אתר ולשוניות בין הפעלות; התחברות רגילה בתוך הדפדפן ואפשרות נפרדת להעברה יזומה דרך תוסף Chrome עם קוד חד־פעמי.
- פרויקטים ותיקיות, שיחות נשמרות, המשך הקשר, חיפוש, שינוי שם, נעיצה, ארכוב, הנחיות פרויקט, קבצים, שינויי Git, worktrees ומשימות מתוזמנות מקומיות.
- חיבור דו־כיווני ישיר לאתר ChatGPT בלי שרת MCP כתנאי לחיבור; בקשות משתמש בשפה חופשית, החלפת הודעות טכניות פנימית, תוצאות וקבצים באותה שיחה.
- מצב האזנה לשיחה המחוברת; שיוך שיחה מקומית לשיחה המרוחקת, תיעוד הודעות וקבצים ומניעת הודעות מקומיות ללא שיחה.
- מצב ChatGPT בלבד ומצב התכתבות זה לצד זה, עם שמירת הבחירה האחרונה; כפתור הדפדפן בחלון Windows ממקד את הדפדפן הצדדי.
- שליטה אוטומטית, שקטה או פיזית, העדפה נשמרת, עצירה וקלט מותנה בתצפית טרייה.
- ספריית קבצים מקוריים עם מזהה, מצב, גודל ו־SHA256; הורדה, שמירת מדיה, העלאה לאתר, העתקה לפרויקט והחזרת צירופים ל־ChatGPT.
- ממשק הגדרות מודל: מודלים מותקנים, פרופילי מהיר/מאוזן/הקשר מורחב, הקשר, אורך תגובה, טמפרטורה, שמירה בזיכרון וזמן המתנה. ההגדרות מיושמות בבקשות הבאות.
- מדיניות סיוע חזותי חכם וחסכוני או שוטף; הכוונה עם צילום חלון היעד ואימות סופי מפורש במשימות הממשק המחוברות.
- כלי `find_login` לחיפוש מקומי בקישורים ובתפריטים שנצפו, סגירת חלונית מזוהה של הדפדפן ובדיקת טופס כניסה.
- כלי `capture_screenshot` לצילום שולחן עבודה או חלון, רישום ה־PNG המקורי וסימון למסירה לשיחה.
- שורת התקדמות חיה, מצב טעינת המודל, שימוש בזיכרון וזמני חישוב שנמדדו.

### תיקונים

- הוחלפה ההסתמכות על תצוגת טקסט וכפתורים כתחליף לאתר בתצוגת הדפדפן המובנה האינטראקטיבית.
- נוסף fallback ל־`crypto.randomUUID` שאינו זמין בחלק מהדפדפנים בגישת HTTP.
- פתיחת יישום נבדקת מול חלון ותהליך; סגירה נבדקת מול החלונות והתהליכים שנותרו. טענת המודל לבדה אינה אישור הצלחה.
- נשמרת זהות יישום היעד כדי למנוע פעולות בחלון המתאם או ביישום אחר.
- פתיחה חוזרת של אותה כתובת באותה משימה משתמשת בחלון שנרשם במקום ליצור לשונית נוספת; הזהות משוחזרת גם בחידוש משימה.
- קריאת לשוניות כוללת לשוניות שאינן נבחרות; מסך New Tab עם לוגו Google אינו מוכיח שכתובת google.com פתוחה.
- חיפוש כניסה מדרג קישורי כניסה/חשבון/תפריט/דואר, כולל fragment של הכתובת, בלי לקבע כתובת אתר בקוד.
- זיהוי טופס התחברות כולל מייל ו־Continue/המשך כאשר כתובת ההתחברות נצפתה; טופס הרשמה לניוזלטר או קישור התחברות בלבד אינם מספיקים.
- חיפוש כניסה מכבד מצב קלט פיזי או שקט; חלוניות אופציונליות של הדפדפן נבדלות מחלונות שמירה והרשאה.
- צילום חלון Chromium קדמי משתמש בצילום מסך של גבולות החלון כדי להימנע מתוכן לבן שמתקבל לעיתים ב־PrintWindow.
- מזהי צילום ונגישות מסונכרנים, חלונית בבעלות אותו יישום מזוהה, ופקודה לא תקינה או נקודה מחוץ ליעד נחסמות לפני לחיצה.
- כשלים חוזרים מזוהים גם כשיש ביניהם פעולת תצפית מוצלחת; הכוונה חזותית אינה מסיימת משימה ללא ביצוע מקומי.
- אימות סופי מסתמך על תשובת בדיקה מפורשת ועל ראיות ההרצה העדכנית. תוצאה לא ברורה אינה מוצגת כהשלמה מאומתת.
- ההאזנה משתמשת במזהי הודעות ובסדר סבבים גם כש־ChatGPT מוציא היסטוריה ישנה מה־DOM; בקשה חדשה אינה נתקעת בגלל נקודת מעקב חסרה.
- הודעות שהסוכן שלח והכוונה שקיבל נבדלות מבקשות משתמש חדשות; מזהי פעולה כפולים אינם מופעלים שוב.
- שחזור שליחה לא ודאית בודק אם ההודעה כבר קיימת, לרבות טקסט מקופל ושינויים בהצגת Markdown, במקום לשלוח שוב.
- הנחיות לצילום מכוונות לכלי הייעודי במקום לניסיון לשתף נתיב ראיה מחוץ לתיקיית הפרויקט או להמציא מזהה קובץ.
- הודעת צילום חוזר אינה כוללת מחדש את ניסוח הבקשה המקורית; תוקנה לולאת צילום שנגרמה מפירוש ״עוד צילום״ כהוראה חדשה בכל צעד.
- אותו צילום אינו מצורף פעמיים כראיה וכקובץ; משימה שחודשה מדווחת על ראיות הניסיון העדכני בלי לצרף צילומים מיושנים מהניסיונות הקודמים.
- מצב מסירת קבצים מתעדכן אחרי אישור שליחה; צילום חלון חלופי אינו מסומן כצילום שולחן עבודה מלא.

### ביצועים

- מחזור בדיקת ההאזנה הפעילה והמתנת תשובת ChatGPT קוצר לכחצי שנייה.
- המודל מקבל את התמונה העדכנית במקום לצבור תמונות מכל הצעדים; המקור נשמר בראיות.
- חיפוש כניסה מקומי מופעל לפני ניחוש קואורדינטות או בקשת עזרה חיצונית.
- פרופיל מהיר מאפשר תשובות קצרות ושמירת מודל טעון; אין התחייבות שכל משימה או התייעצות חיצונית יהיו מהירות יותר.

### אימות

- 93 בדיקות Python עברו; לאחר שינוי מצב המסירה האחרון עברו 19 בדיקות החיבור והראייה הרלוונטיות. גם תחביר JavaScript ובדיקות המזהה בנייד והתוסף הסינתטי עברו.
- ניווט אמיתי ב־Edge הגיע דרך קישור באתר למסך כניסת וואלה, עם מייל והמשך, בלי הזנת פרטים ובלי לשונית נוספת במסלול המתוקן. זמן הניווט המקומי: 7.75 שניות; צילום הסיום נבדק גם חזותית.
- בדיקת צילום סופית: פעולה אחת, PNG אחד בגודל 1792×1120, צירוף אחד ואישור קבלה של ChatGPT. 9.89 שניות מתחילת משימת הסוכן עד השליחה, 18.56 שניות מהבקשה כולל תגובת ChatGPT הראשונית.
- שמירת העדפות סיוע אחרי רענון, הצגת התקדמות, שמירת נתוני אתר בין תהליכים והעברת קבצים מקוריים נבדקו. בבדיקות קודמות אומתו גם fixture של קלט שקט/פיזי וסגירת Chrome בפועל.
- פירוט הראיות, כישלונות הביניים והמגבלות נשמר ב־[VALIDATION.md](VALIDATION.md). מצב הסיוע השוטף לא נבדק בתרחיש חי מלא; הטלפון עצמו לא הופעל בבדיקה. אין אימות כללי לכל משחק/יישום או לשליטה פיזית במסך נעול.

### תיעוד וגרסה

- README עודכן עם כל תחומי העבודה, הוראות שימוש, הגדרות, תיקונים, בדיקות, זמני מדידה, מפת קוד ומגבלות.
- תוקנו תיאורים ישנים: השרת מוגדר להאזנה ברשת עבור Tailscale, בדיקת הממשק נעשתה בהמשך בתוך המוצר, וחיבור ChatGPT שולח מידע לשירות חיצוני.
- נוסף יומן גרסאות וכלל תחזוקה מחייב ב־AGENTS.md לכל תיקון/עדכון/שדרוג עתידי.
- גרסת החבילה הועלתה מ־0.2.0 ל־0.3.0; ה־API משתמש בגרסת החבילה המוצהרת בקוד במקום הערך הישן 0.1.0. שינוי מספר הגרסה אינו מפעיל מחדש שרת שכבר פועל.
- לאחר עדכון הגרסה עברו 11 בדיקות API ב־3.45 שניות; נבדקו התאמת מספר הגרסה בחבילה וב־API, קישורי התיעוד, נתיבי הקוד וקידוד UTF-8. התוכנה הפעילה לא הופעלה מחדש לצורך עדכון התיעוד.

- Fixed desktop launcher race between background and visible startup using start.ps1 -SkipDesktop. Verified normal interface shutdown followed by shortcut launch produces a visible agent window.

## 0.8.0 — 2026-11-06
Added model-independent CMD selection to run_shell alongside PowerShell. Native script execution preserves command syntax and records shell identity. Existing PowerShell calls remain compatible. Windows permissions still apply.

## 0.9.0 — 2026-11-06
Added task-owned live pipe command sessions (start/read/write/stop), output logs and exit status. Sessions are in-memory and do not survive service restarts. No PTY/full-screen SSH or password input support. The runner polls active sessions instead of accepting a premature final answer. Windows close failures now include actual Win32 codes and remaining windows rather than an ambiguous exception; no privilege bypass or force kill.

## 0.9.1 — 2026-11-06
Reject nested PowerShell -Command wrappers before execution, with corrective feedback. Shell error records are flagged even with zero native exit status; identical failed shell calls stop after two attempts. Runtime identity reports the actual executor PID and elevation, independent of the desktop UI.

## 0.9.2 — 2026-11-06
An explicitly elevated launcher replaces idle non-elevated agent backend, MCP gateway and desktop runtime. Tool subprocesses inherit backend elevation. Active tasks block replacement. Desktop must close normally. This does not elevate unrelated applications or bypass UAC. Shared Ollama services are not restarted.

## 0.10.0 — 2026-11-06
Added actual Ollama memory status and sidebar load/unload toggle beside model name. Direct MCP model_memory_status/model_memory_control work without model inference, including unload_all. Installed models only; no deletion/download. Active agent tasks block memory changes. Future inference can reload a model; other GPU processes are untouched.

Quick model selection: click the model name in the sidebar footer to list installed models with residency and GPU memory. Selection unloads the previous primary model, loads the chosen model, verifies residency and persists the selection for future tasks. On failure the previous selection remains (its memory may already be unloaded). Active tasks block switching; a separately configured coding model remains unchanged. The same switch action is available through direct MCP without inference. Fixed memory-tool registration order before the executable gateway starts.

Validation for 0.10.0: 160 tests passed (27.43s), including four mocked memory-control cases; JavaScript syntax passed. Live deployment/visual interaction pending: Windows UAC restart was canceled. No live success claimed.

## 0.10.1 — 2026-11-06
Removed the fixed 30-step task cap. Tasks can continue while working toward completion; cancellation and error handling remain. Two consecutive identical silent shell executions now block the next duplicate with corrective feedback; repeated refusal to change strategy pauses with a concrete error. Empty output explicitly does not prove target absence or success. Prompt guidance prioritizes exact user-provided paths and visible diagnostic errors. Applies independently of model choice.

## 0.10.2 — 2026-11-06
Task diagnostics and MCP responses include observed phase, model step, active tool arguments, last action result, waiting reason, elapsed phase time and polling requirement. wait_task observes for up to 20 seconds and emits progress/5-second heartbeat where the MCP client supports notifications; no guarantee the client displays unsolicited updates after a call ends. Running-state bookkeeping no longer hides the last real execution phase. Explicit administrator launch also replaces idle services with an older reported version; active tasks still block replacement and UAC is not bypassed.

The in-app global activity panel now shows model step, unknown total explicitly, completed-action count, current arguments, waiting reason, expectation and a 12-action execution timeline with command arguments, compact output and failure state. The same structured execution data is returned to MCP. Tool-returned is distinct from task verification.


0.10.4 (2026-11-06): Manual unload pauses active agent jobs and persists disabled local inference until explicit load/switch. Main and coding inference respect this flag. External Ollama clients are not controlled. Live restart/VRAM acceptance pending.


0.10.5 (2026-11-06): Preserve process name when executable-path access fails. Application inventory exposes unresolved title matches and refuses verified absence/closure when identity is unresolved or close delivery failed. Generic fixture added; live application closure not yet verified.


0.11.0 (2026-11-06): Configurable screenshot transport JPEG quality (30–95) and longest edge (640–3840), default 1600/75. Settings UI and MCP screenshot_settings tool; applies to local inference images, requested screenshot exports and ChatGPT visual evidence. Originals retained for native-coordinate input. File size is content dependent; no fixed KB guarantee. Live delivery/restart acceptance pending.


Vision benchmark — 2026-11-06: Actual local Qwen screenshot feedback, one desktop capture, warmed model, two runs per variant in reverse order. Prompt differed only in trial number to reduce prefix reuse. Original 1792x1120 PNG 1,206,987 bytes: 3.010/2.947 seconds. JPEG quality35 same dimensions 143,000 bytes: 2.836/2.856 seconds. JPEG quality35 960x600 49,413 bytes: 1.538/1.463 seconds. Prompt tokens 2022/2022/632 respectively. Simple app/text-label identification only; no OCR or coordinate accuracy acceptance. Original/JPEG responses incorrectly guessed Edge/Chrome for embedded Local Agent browser. Small version recognized Local Agent but fine text visibly degrades. Raw results: E:/AI/artifacts/vision-benchmark/results.json. This does not benchmark MCP latency or prove general accuracy/speed. Settings were not changed; model unloaded afterward if initially absent.

## 0.12.0 — 2026-11-06
- Added optional `image_ocr` tool and isolated CPU Hebrew OCR worker; workspace-confined input, timeout, explicit setup errors, raw and layout-adjusted evidence and review-required flag.
- Installed Hebrew-specific ONNX recognition locally (~206 MB); no persistent GPU model. Qwen OCR-assisted trial remained inaccurate and was not accepted.
- Verified real adapter recognition of the provided image in 7.07 seconds; two regression tests passed. Text is substantially readable but NOT an exact transcription: remaining letter, punctuation and layout errors are known. Full agent task-runner test stalled during runner initialization and was canceled; no live deployment or end-to-end acceptance claimed.


## 0.13.0 — 2026-11-06
- Separate local/ChatGPT screenshot sizing and quality, UI/MCP controls, including screenshot guidance file-path transport.
- Optional cached Hebrew OCR hints alongside local vision; errors remain explicit and OCR never proves success.
- Enforce feedback-off for direct consultations; add transcription review purpose and MCP feedback preference tool.
- Validation: isolated transport/OCR tests; live activation and full ChatGPT roundtrip not verified.

### Background window capture and region evidence — Unreleased, 2026-11-07
- Target-window capture uses PrintWindow when the worker session is non-interactive, even if Windows still reports that HWND as foreground. Failed foreground GDI capture falls back to the identified window. Background evidence never authorizes physical input.
- capture_screenshot accepts an optional region [left, top, width, height] in source-image pixels for desktop or window scope. Invalid bounds fail explicitly. Original evidence and desktop offsets are preserved; normal transport compression follows cropping. Available through agent tools/natural-language MCP tasks, with no new persistent setting.
- Dense latest visual evidence receives a compact retry before context-budget failure; current image remains attached and durable history is preserved.
- Arbitrary application rendering on a locked Windows desktop is not guaranteed. No unlock or secure-desktop bypass is performed.

### Tabbed application progress — Unreleased 2026-11-07
- Prioritize selected tabs and actionable controls when compacting dense UIA evidence; report selected_tab separately so a final tab is not lost behind restored tabs.
- Block identical physical input after two visually unchanged attempts, ignoring changing observation IDs. Preserve alternate actions and allow retry after image changes. Pixel equality is evidence of no visible progress, not proof of task failure.
- Normalize UIA click to Invoke without guessing coordinates. Expose modal/selected control state and preserve it in compact context.
- Planning guidance preserves unrelated tabs, creates new content separately, reads exact errors and verifies unobstructed final content before screenshot delivery.
- Follow-up generic input fixes: Unicode packet pacing (12ms per code point), CRLF normalization and real Enter/Tab events; exact observed control_name selection for UIA actions with uniqueness checks, as an alternative to model-confused numeric refs. No application-name-specific dispatch.


### Browser evidence, Git and APC import continuation — 2026-11-07

- Extended existing embedded-browser input with frame-bound virtual move/drag, coordinate normalization, observed region references and an owned Qt widget-event drag backend. Windows physical cursor is not used by this adapter. Isolated runtime supports distinct API/CDP/IPC identity; production defaults are unchanged.
- Real Engine tests exposed hidden-renderer CDP drag timeouts and a model-context reducer that discarded region labels/geometry. Errors now retain exception type, uncertain pointer actions stop blind replay, and compaction preserves region identity. Practical drag acceptance is still pending; failed runs retained under virtual-pointer-{refs,active,qt}-20261107.
- Added shared Git status and clean-base worktree creation. Unborn/dirty repositories preserve work and explicitly require manifest candidates; no reset/force/automatic commit. Local, HTTP and MCP Git status use the same adapter. Public connector activation remains pending.
- APC raw-index import now distinguishes entity source_hash from explicitly declared file content_hash, normalizes term arrays, rejects unsupported non-file entities with reasons and reports provenance/conflicts. Source contract: pinned APC inc/project_map.php entity_hash/addDoc. This is partial typed import, not full entity-graph parity.
- Git-aware indexing honors cached/untracked nonignored inventory. Traversal is limited to 100,000 entries/30 seconds and reads to 100 MB; read/traversal failure rolls back index changes. Resumable chunks, watcher-based optimization and large-project performance acceptance remain pending.
- Tests: earlier full development regression 224 passed in 46.76s; subsequent focused Git/API/browser 10 passed in 4.15s; browser/APC/context 15 passed in 2.34s; visual-context/inventory/APC 4 passed in 0.92s. These are fixtures, not final QA/QC or release acceptance.
- Production was not restarted. All plan completion gates remain open where no practical evidence exists.


### Verified pointer and model catalog/resource continuation — 2026-11-07

- Real Engine virtual-pointer task 86b2fa745b1f481a829573eb373fcfed passed in 40.20 seconds; retest 59c66c53c40345e09998ad5a143e6537 passed in 38.77 seconds after timer release handling. Synthetic page independently recorded clicked and dragged; final waiting_review. Evidence in virtual-pointer-context-20261107 and virtual-pointer-release-timer-20261107/acceptance.json. Both unloaded the model. This supersedes the earlier pending drag result, not general browser compatibility.
- Full regression at that revision: 231 passed in 51.06s (regression-context-pointer-20261107/junit.xml). Later candidate cross-process lock/API tests: 4 passed in 1.56s. Model catalog/core/context: 28 passed in 16.53s.
- Candidate patch/test now hold a Windows byte-range writer lock across processes, released by OS exit. Activation/Guardian ownership is still pending.
- Added persistent Ollama download jobs, progress, cancellation/interruption recovery and explicit resume with shared local/HTTP/MCP services and readable installation controls. Downloads do not select/load models. IAB on isolated port18979 requested the already installed qwen2.5-coder:7b, observed installed/verified, and Ollama showed zero loaded models. Evidence model-catalog-live-20261107/ui-install-evidence.json and catalog-ui.jpg. This verifies cache/reverification, not a fresh multi-GB download or public connector.
- Added initial durable model resource ownership shared by inference, coding advice and memory control. Internal switch evicts only recorded managed models; unknown external resident models block admission. Explicit user unload/disable remains separate. Resource integration is under test; external GPU telemetry, hardware budget admission and queue fairness remain unfinished. Hugging Face catalog/install and Guardian remain unfinished.
- Model/download/resource components are native Hub code, not APC ports. APC typed file import provenance is stored in context_import_reports; unsupported schema/entities report explicit reasons.
- Temporary isolated API7172/18979 remains for QA; old isolated15956/18977 also remains. Production unchanged. Full plan is not complete.


### Scoped coding worker and indexing efficiency — 2026-11-07

- Added a short-lived patch-only Python worker process using installed models and structured output. No model-provided shell/desktop tools. Parent validates allowed paths, original hashes, candidate revision, task/guidance revision, preserves selected acceptance tests, stages changes and runs tests. Same-account process isolation is not an OS sandbox. Work packets are persisted with original objective, source hashes, constraints, guidance and acceptance tests.
- Shared candidate_repair is registered for local tools, HTTP and MCP. Review UI displays persisted test results with revision and output. Full immutable WorkPacket/activation contracts and public long-running MCP delivery remain unfinished.
- Service-level real-model microbenchmark: Qwen3.5:4b 6.56s and Qwen2.5-Coder:7b 6.28s, both exact tests passed with original source/tests preserved. Models were tested serially and unloaded; default unchanged. Evidence coding-worker-benchmark-20261107/benchmark.json. This is a narrow worker diagnostic, not broad Phase3 model selection or completion of the catalog delivery gate.
- Engine worker delegation test e23844df2a314b4d8cb566f850305e25 (29.69s) failed the requested execution path: model used candidate_patch/test instead of candidate_repair. Required-tools flag false; retained failure evidence coding-worker-engine-20261107/acceptance.json. A new required-worker run is in progress.
- New code tasks reuse existing index instead of forcing a full scan. First index still scans; source handles revalidate hashes and search includes snapshot identity/freshness. No watcher/chunked resume claim. A 20-project/400-file fixture scanned in 3.36s; scoped search/overview in 0.218s, no model (context-many-projects-20261107/result.json).
- Fixture results: resources/memory/core 30 passed in 15.11s; context/resources/memory 13 passed in 2.89s; scoped worker/API/memory 9 passed in 3.10s; latest worker/API/ownership 6 passed in 2.98s.
- APC contribution remains the documented source/work identity, context/index metadata and history contracts. Resource ownership/model installer/worker process adapters are native Hub implementations. No production restart, release or commit. Full plan still in progress.
### Unreleased continuation — 2026-11-07: public model discovery

- Added public Hugging Face GGUF search/details/install to shared local/HTTP/MCP and UI paths, recording license/revision/file provenance. Raw HF aliases cannot bypass inspection. Restart/cancel retains provenance; a changed repository revision fails verification explicitly.
- Five provider/catalog fixtures passed. IAB downloaded the official Qwen 0.5B Q4_K_M GGUF and observed installed/verified, with no loaded model. Scope: installation integrity, not inference quality or public connector acceptance. Split/private/projection formats remain unsupported; repository revision is recorded but not pinned.


### Unreleased — 2026-11-07

- Removed the separate 300 KB generic text-read rejection using streaming paged reads with change detection. Source review no longer cuts a function body at 2,200 characters while labeling it as a complete range.

- Source investigation merges delivered line intervals before advancing, preventing pagination cycles. Fast searches prefer all-term file matches across chunks with partial fallback; APC search policy remains unchanged. Mutable inference progress follows stable history to avoid invalidating its prefix every turn.

- Fast source tools accept exact indexed relative paths with live hash verification. Removed inferred intermediate summaries after a live trial invented absence of uninspected code; retained measured excerpts instead. Final answers receive a bounded local source consistency review, explicitly not independent QA. continuation: memory and product shell
- Added chronological conversation_history with exact-text cursors across old requests, results, actions and events. Added revisioned explicit continuity notes shared by HTTP, MCP and the UI. Current objective is anchored in the fixed model prefix. Full retention does not imply an unlimited model input window.
- Added Hub-native navigation overflow, categorized settings, safe text-only Markdown rendering, conversation memory dialog and a consistent responsive design layer. Plugins/skills and RAG have separate navigation; unimplemented installation capabilities remain explicitly labeled. The embedded native browser is a separate surface still undergoing repair.
- Added durable factual execution state, bounded tool discovery, truthful source continuation and direct-index-refresh status synchronization. Metadata fast path retains periodic content-hash reconciliation.
- Guardian worker releases have independent journals, drain fencing, nonce health probes, observation, and health-validated rollback. Scope is the patch worker only; whole-application self-update remains incomplete.
- These are development changes, not a production release. No production restart or release commit.

- Development source: embedded-browser toolbar styling, portable single-site transfer helper location and explicit transfer errors; invalid/busy requests no longer consume the pairing code. Added Qt Manifest V3 extension manager with pending/completed distinction and shared local/MCP adapters. Real Qt lifecycle and public connector acceptance are still pending; no production restart.

- Optional source-bound memory review now has shared persisted settings, UI controls, local tool, browser-director path and caller-driven MCP request/reply adapters. Off by default. Identical requests are cached, browser dispatch is claimed once, unavailable context cannot confirm a claim, source edits invalidate feedback, and conflicting replays are rejected. Real ChatGPT acceptance pending.
- Native extension QA found that enabling a valid installed test extension terminates Qt in this environment. Enabling is explicitly blocked in shared service/UI until resolved; installation is not advertised as a working extension. No production deployment.

- Memory review now requires a verbatim evidence quote within the selected source excerpt to reject guessed/mismatched source IDs before transmission.
- Coding worker now parses proposed Python before applying changes and gets one bounded retry with the parser error; invalid proposals leave the candidate unchanged. Twelve focused tests passed in 8.78 seconds before the additional quote check; real Guardian rerun remains pending.

- Literal history queries with no matches now return an explicitly labelled chronological fallback page; this avoids repeated translated search misses without falsely labelling turns as matches. Task summaries append the actual memory-review status independently of model wording.

- New conversation submissions query recent context and unresolved actions directly instead of deserializing every historical task. Chronological summary pages bound text in SQLite. Added relevant indexes without deleting history.
- Replaced embedded-browser oversized dark start page with a compact responsive welcome view. Native visual acceptance remains pending.

- MCP task observation now returns pending memory reviews immediately to the caller and retrieves current review status instead of replaying stale action results. Replies do not resubmit or duplicate the original task. Public connector activation/acceptance is still pending.

- Conversation viewport now loads 30 chronological turns per page without internal model message arrays. Earlier pages and return-to-latest retain original history. Tool evidence loads on expansion instead of every refresh. Ordinary chats no longer materialize full history for empty bridge correspondence. Native Hub implementation, not APC-derived.

- Added durable decision anchors: exact user-request quotations with source hashes, optional later-source supersession, retained old versions and paged access. Shared local tool, HTTP/MCP functions and memory-dialog source inspection. Labels/supersession remain annotations, not fresh authority. Included recent anchors and current request ID in model continuity packets. Initial real Engine trial failed corrected-source selection and recall; failure retained at conversation-anchors-engine-20261107/acceptance.json; rerun in progress. Native Hub code, not an APC port.

- Browser memory feedback now sends review_id and accepts only a structurally valid reply with that exact ID. Missing/mismatched IDs and malformed values become unavailable, never confirmation.

- Retained ChatGPT feedback now enters future conversation context with source quotations and current pending/reviewed/stale status. Added paged feedback history through shared local/HTTP/MCP services and the memory UI. Final task status rereads the persisted review instead of repeating a stale action snapshot. Contradictions remain separate evidence; originals are never overwritten.

### Unreleased continuation - PLAY connections, 2026-11-07
- Extended the existing browser dispatcher with versioned PLAY instructions and the registered local tool catalog; no second dispatcher or extension requirement. Added explicit new-browser-conversation setup. Bootstrap status distinguishes sending from verified remote response.
- Persisted per-chat transport preference, ChatGPT link and favorites; exposed HTTP/MCP controls and a shared UI. Reject conflicting links and changing active/uncertain handoffs. Selecting MCP does not launch the browser.
- IAB QA found and fixed a detached-DOM initialization error which had emptied the connection dialog. Checked saved MCP preference/favorite/link after reload on isolated port18984.
- 42 focused fixtures passed before the final new-conversation addition; full regression and newest fixtures are in progress. No production restart/release, public connector or automatic native-browser acceptance claimed. Native Hub implementation; APC attribution unchanged.

2026-11-07 latest validation: full regression306passed95.20s; subsequent focused bridge/API/protocol run43passed23.91s includes the newest new-conversation bootstrap fixture. Full-suite collection preceded that one added test. Both runs exited0. Actual automatic browser/public connector acceptance still pending.

2026-11-07 update: added native AI connection catalog/cards for ChatGPT (Web PLAY/MCP), with Claude/DeepSeek explicitly not implemented. Reviewed APC browser/local-bridge candidates in docs/APC_BRIDGE_REUSE_REVIEW.md and manifest; no bridge code port claimed. Latest44 focused tests passed13.00s before connector catalog addition. Live isolated PLAY setup reached loading/not-ready error; fixed visible opening/attention status and45-second setup bound. Signed-in native bootstrap remains unverified.

Unreleased follow-up — 2026-11-07: opening an already-existing saved ChatGPT tab now rejects a not-ready connection instead of returning it as a successful open. It exposes the observed reason and shows the tab before the controller can replace its conversation context. New regression covers login/loading failures without opening duplicate tabs.31 bridge/transcript/PLAY tests passed6.00s. Native Hub fix, no APC code copied; production activation and live authenticated acceptance pending.

Unreleased — 2026-11-07: stopped/restarted PLAY sessions now retain uncertain outbound messages when selecting another conversation or starting listening again. Shared controller refuses these operations until the original delivery is reconciled; stopping does not discard or resend it. Regression simulates persisted stop/restart, checks original transcript/state unchanged and allows returning to the original local context.50 bridge/transcript/protocol/API tests passed13.31s. No production activation or authenticated live acceptance claimed; native Hub implementation, not APC-derived.

Unreleased — 2026-11-07: ChatGPT transport tabs and saved-route selector now stay synchronized. Choosing MCP/PLAY in either control updates the displayed panel and the value submitted on save. JavaScript syntax check passed; live UI persistence retest pending. Native Hub fix, no APC reuse.

Unreleased — 2026-11-07: provisional ChatGPT local-chatgpt URLs can now transition to their permanent /c/ URL without a second handshake/local chat. Adoption requires the same tab plus exactly one observed new message matching the pending outbound text; unrelated pages/tabs are rejected. The shared transcript binding updates before the saved browser binding, retaining pending evidence.32 bridge/transcript tests passed6.92s. Live post-fix repeat remains pending. Native Hub fix, no APC code copied.

Unreleased — 2026-11-07: PLAY now distinguishes typed preflight blocks (login, unavailable composer, active generation, existing draft) from uncertain submission. Drafts are preserved; observed preflight blocks record not_sent/connection_attention and a machine-readable reason. Other send exceptions remain submission_uncertain.51 focused tests passed13.63s; after clearing stale reason metadata,26 bridge tests passed5.59s. No APC reuse, production activation or new live success claim.

Unreleased — 2026-11-07: connection probes now expose draft_present, generating and send_ready separately from authenticated composer readiness. UI no longer describes an observed draft/generation as ready to send. No draft contents are exposed in probe metadata. Actual IAB saw a retained draft beginning with PLAY bootstrap; its provenance still needs exact verification before recovery. Screenshot browser-chrome-20261107/play-existing-bootstrap-draft.png. Native Hub change; production unchanged.

Unreleased — 2026-11-07: connection diagnostics identify a retained draft only when its complete text matches recorded local-agent outbound content (line-ending normalization only). Probe returns source message/chat/status, not draft text. Human drafts, prefixes and edited versions do not match.34 bridge/transcript tests passed6.54s. This adds provenance only; no automatic clearing/resubmission or completed recovery claim. Native Hub code, not APC reuse.

Unreleased — 2026-11-07: added shared reversible ChatGPT draft archive/list/restore service, HTTP endpoint, MCP chatgpt_saved_drafts and PLAY UI controls. Archive commits original text locally before clearing; rechecks URL/text/generation; restore requires original URL and empty composer. Copies remain, nothing sent.19 draft/API fixtures passed7.74s and shell.js syntax passed. Live UI/MCP recovery acceptance pending; native Hub code, not APC-derived.

- Unreleased native Hub memory-feedback repair: explicit historical result reads are retained as assistant reports in answer review, separate from user authority. Memory-only feedback tasks now render the saved correlated review status/evidence directly rather than allowing another local-model rewrite to reverse the verdict. 28 focused fixtures passed8.35s; new final-render path not yet live-verified. No APC code port.

- Memory answer validation now retains saved remote feedback (including verdict, status and source reference) returned by history tools. Explicit assistant reports survive source-read ordering. This addresses observed live loss of already-received feedback;30 focused fixtures passed4.66s. Full/live retest pending.

### Unreleased — 2026-11-07

- Removed the separate 300 KB generic text-read rejection using streaming paged reads with change detection. Source review no longer cuts a function body at 2,200 characters while labeling it as a complete range.

- Source investigation merges delivered line intervals before advancing, preventing pagination cycles. Fast searches prefer all-term file matches across chunks with partial fallback; APC search policy remains unchanged. Mutable inference progress follows stable history to avoid invalidating its prefix every turn.

- Fast source tools accept exact indexed relative paths with live hash verification. Removed inferred intermediate summaries after a live trial invented absence of uninspected code; retained measured excerpts instead. Final answers receive a bounded local source consistency review, explicitly not independent QA. project/PLAY dispatch repair
- Shared conversation folder binding through local tools, HTTP, UI selector and MCP; history preserved and active task workspace immutable.
- Explicit absolute file access for desktop/code; discoverable development tools in PLAY desktop mode.
- Feedback timeout receipt reconciliation and restart recovery for completed tasks.
- Native Hub changes; no APC source copied. Validation pending live acceptance.

### Project continuation repair follow-up — 2026-11-07 (Unreleased)

Candidate development now accepts code and desktop/PLAY tasks consistently across local tools and the HTTP/MCP API. A later task in the same persistent chat and same project can inspect, read, test and patch its existing candidate; unrelated chats remain rejected. Candidate responses include the actual isolated `candidate_path` separately from the original `source`. Large manifests are summarized only in model input, with full evidence retained in action logs. File reads return continuation offsets instead of overflowing the model context. These changes are native Hub work, not copied APC components.

The live audit instance on port 18984 has loaded the fixes. The public ChatGPT MCP connector still addresses a different instance/database: local gateway verification is not proof of public deployment. No source candidate has been activated or production release published.

Follow-up: the live 4B run initially repeated tool enabling/inspection because only its latest tool group fit inference input. A bounded factual ledger of successful tool names now survives context compaction without changing the original objective or durable history; candidate Git detail is summarized separately. After reloading and resuming the same task, actual candidate_read and paginated read_file calls completed and task519a0e529fb44622982e250c38872df2 reached waiting_review. This verifies resumed execution, not the correctness of every claim in its generated summary or completion of the entire development plan. PLAY result evidence now also includes candidate/project/context tool results.

### Supervised code execution — 2026-11-07
The shared PLAY/MCP director contract now assigns map retrieval, task decomposition and evidence review to the supervising model. It requests focused indexed sources/related tests and delegates candidate repairs to the configured coding model. New MCP `coding_model_settings` reads/changes the same persisted coding model as the UI without replacing the general/vision model. In the audit instance the previous coding_model was empty; it is now saved and read back through MCP as `qwen2.5-coder:7b`. This confirms configuration, not yet a completed Coder repair. Candidate/project/context actions are included in PLAY feedback. Resuming an existing handoff restores its authorized objective if pause handling had cleared it.

Regression run after context/progress fixes: 353 passed in92.35s. Subsequent supervision changes:52 focused tests passed, one protocol ordering assertion failed and was fixed by retaining the original transport rule first; the protocol/API rerun passed3 tests. Final combined verification follows. Public MCP deployment remains unverified.

Final checkpoint for this repair: full suite353 passed in96.35s; after the last catalog-focus change,8 binding/protocol tests passed in4.26s. Desktop-dispatched coding now exposes the development catalog without unrelated UI schemas; explicitly enabling desktop/browser groups restores those tools. Live resumed task c6d725a36a134b708a3e8dd1e6528f9f observed missing index, ran context_refresh (234 indexed files), and then context_search returned source references. Evidence: E:/AI/audits/browser-chrome-20261107/map-resumed-mcp.json. This is actual local agent execution observed through the local MCP facade, not a claim that the entire delegated development task or public connector deployment is finished.

### Unreleased — 2026-11-07

- Removed the separate 300 KB generic text-read rejection using streaming paged reads with change detection. Source review no longer cuts a function body at 2,200 characters while labeling it as a complete range.

- Source investigation merges delivered line intervals before advancing, preventing pagination cycles. Fast searches prefer all-term file matches across chunks with partial fallback; APC search policy remains unchanged. Mutable inference progress follows stable history to avoid invalidating its prefix every turn.

- Fast source tools accept exact indexed relative paths with live hash verification. Removed inferred intermediate summaries after a live trial invented absence of uninspected code; retained measured excerpts instead. Final answers receive a bounded local source consistency review, explicitly not independent QA. PLAY recovery
- Persist pre-submit versus submission-started phases; restore interrupted feedback after restart without duplicating submitted messages. Complete only full owned drafts (ignoring rendering whitespace), preserving edits and partial drafts.
- Restore embedded page viewport before composer preparation; record compact delivery diagnostics without draft text. Native Hub changes, no additional APC code copied.

### Unreleased — bidirectional failure feedback, 2026-11-07
Continuous PLAY now returns failed/blocked execution results and exact tool errors to its director without clearing the original authorization. Paused/cancelled work remains stopped. Recovery instructions require inspection of uncertain effects and prohibit bypassing permissions or approvals. Model context retains bounded source refs/cursors and the latest schema error, shared across models/tasks; repeated errors report the actual tool rather than a generic window message. Native Hub implementation; no APC code copied.

### Unreleased — supervised repair recovery follow-up
- Restored legacy handoff feedback without an action_id using its task identity; continuous failures remain actionable to the director.
- Completed inference records the selected warm model as managed, allowing a subsequent isolated coding worker to switch it out. Unknown other resident models remain protected.
- Local tools now expose model_memory_status, using the same backend as UI/MCP, instead of requiring ollama on PATH. Native Hub changes; no APC code copied.

- Supervised candidate_repair now yields measured test/diff/error evidence immediately to the director (PLAY or coding guidance); no executor replanning loop after a repair attempt. Identical source proposals are rejected without staging a revision. Failed shell feedback now retains exit code and bounded actual output.


### 2026-11-07: observed ChatGPT/Qwen self-repair acceptance
Real Web PLAY step 014 used Qwen2.5-Coder 7B to fix BridgeTranscript.link URL validation in isolated candidate revision 4. Model time 44.33s; acceptance and existing tests: 12 passed in 2.44s. Independent hash checks confirmed protected tests unchanged. ChatGPT received actual diff/results, requested read-only review step 015, then accepted the isolated repair for Codex integration review. Evidence: E:/AI/audits/play-ui-20261107/self-repair-acceptance.json and director-review-complete.png.
Codex integrated only the hash-verified source change and independent acceptance fixture into shared source. No production deployment or public MCP parity is claimed. Earlier full suite: 366 passed in 94.48s; post-integration full regression is being recorded separately.
Fixed global evidence compaction: diff changed-file counts and bounded path summaries survive omitted patch bodies; omitted changes no longer appear as an empty files list. Focused model-context regressions: 12 passed in 0.11s. These are native Hub fixes, not copied APC components.
Remaining: production activation, public MCP end-to-end parity, full Guardian upgrade/rollback acceptance and broader implementation-plan/UI QA. The full plan is not complete.

2026-11-07 Git acceptance (in progress): user authorized MellowYAK/MellowCodex publication and subsequent validated-change commits. Agent preflight initially repeated filtered empty ls-remote output; paused that read-only task, supplied precise director guidance, and a second agent task observed REMOTE_EXIT=0 REF_COUNT=0 with credential.helper=manager. Global shell evidence guidance now recognizes legitimate empty listings and asks for one explicit count/exit check instead of repeated filters. Publication rules added to AGENTS.md; .gitignore excludes runtime secrets/databases/profiles/artifacts. No push success asserted at this checkpoint.


### Git publication and runtime recovery — 2026-11-07
Agent task d013a2a334d343718be75384e29ef44e performed the initial commit and push to https://github.com/MellowYAK/MellowCodex, branch main, commit b535fb37f8d3181914d3142e7de6993cdf8779f7. Its command output confirms matching local/remote HEAD and clean status. Codex reviewed 239 staged blobs (1,714,965 bytes) before publication; no scanned credential patterns, sensitive extensions or oversized files were found. This was supervised execution with explicit director commands, not an unsupervised Git benchmark.
Audit runtime 18984 restarted as PID23984 with current evidence-compaction/shell-guidance fixes. PLAY restored connected/listening with no pending outbound replay. Agent task af144d8db2d343278a4afb6f4a24771f then executed project_git_status and one run_shell status check, correctly interpreted empty output as clean and completed without the earlier loop. 14 focused Git/model-context regressions passed in2.84s after the shell guidance edit. Production/public MCP services were not restarted or upgraded.
Native Hub changes; no APC code imported in this checkpoint. The wider technical plan, public connector parity, full Guardian deployment/rollback acceptance and UI QA remain incomplete. Future completed validated changes are to be committed/pushed by the agent under AGENTS.md publication rules.


2026-11-07 public MCP Git acceptance: task 6d06fb7c5f94424e9cd7194a78f39178 executed run_shell through the public connector and returned equal local/remote main hashes b618f0699ec6fc1bc01e7f300bb8f6ae083e7e1b, exit 0, clean status. This verifies actual public-MCP Git read access. Initial attempt in an older conversation was rejected before execution with HTTP409 because an unrelated prior action remained uncertain; that history was preserved. The read-only Git test used a separate persistent Git conversation. This does not establish discovery of all new development/memory tools or autonomous repair/deployment parity.

### Unreleased — measured component navigation (2026-11-07)
- Fast project investigation can select up to three existing implementation paths from its measured filename map before keyword fallback. Every selected component is read and its relationships inspected through recorded agent tools. Unlisted/invented paths are rejected.
- No additional APC code was copied; this change belongs to the separate fast investigation path. Model interpretation still requires real-task acceptance.

Fast source packets additionally include AST-measured Python BaseModel field declarations, required/default expressions and source line references. This is a local deterministic aid, not an LLM conclusion; validators, inheritance and runtime consumers remain explicitly unverified by these declarations. No APC components were copied for this change.

- Trial 45 ended waiting_review after 158.83s; unload verified zero loaded models. Observed late source-review state overwriting cancellation; added a persisted pause/cancel check after review before state transitions. This control fix has targeted regression coverage; a real cancellation retest has not yet been run. Semantic source-understanding acceptance remains failed.

### Feedback continuity follow-up (2026-11-07, Unreleased)
- Preserve director guidance and required-tool expectations in focused source synthesis, instead of dropping them when rebuilding the model packet.
- PLAY accepts an optional validated execution mode (code/inspect/browser/desktop); legacy requests retain desktop mode.
- Recover a virtualized conversation cursor from a confirmed outbound message ID when both human cursors are absent. Unknown history without a stable anchor remains blocked.
- Validation: 72 context/engine fixtures and 46 bridge/protocol/guidance fixtures passed. Live transport acceptance remains in progress; not a production release. No APC code added in this change.

### PLAY conversation-load recovery (Unreleased, 2026-11-07)
- Recognize the visible ChatGPT conversation-load error separately from login/loading. Retry only the bound URL, at most twice per bridge session, at least 30 seconds apart; preserve cursors and never resend pending messages. Refuse recovery during drafts, generation, overlays, login or uncertain sends.
- 50 focused bridge/protocol fixtures passed; live recovery not established because the saved conversation was no longer found in the product browser inventory. No new APC code.
# Unreleased — local-model recovery, 2026-11-07

- Separate focused director source instructions from broad autonomous discovery instructions; preserve project obligations.
- Add durable source-range/hash requirements to the existing Guidance service and expose the same contract through MCP/HTTP and PLAY v3. Exact reads use the existing runner, with recorded actions, coverage checks, revision/epoch fencing and no automatic repeat of failed chunks. A source-coverage failure waits for review rather than implying a human approval is needed.
- Fix coverage accounting for an excerpt whose last requested line is empty. Add negative checks for missing lines, mixed hashes, invalid paths/ranges and compacted text.
- Reject truncated model responses before tool dispatch or completion; preserve packet/finish diagnostics for review. Per-call inference profiles allow controlled reasoning/output-budget diagnostics without changing saved preferences.
- This is native Hub work; no new APC code was imported. Semantic acceptance and deployed transport verification remain incomplete; see VALIDATION.md.

Unreleased — 2026-11-07: read-only source synthesis displays exact observed line coordinates, retaining raw evidence and falling back to raw formatting before a budget would evict the final range. Context tests 41 passed; related context/contracts tests 27 passed. Not deployed; wider model reasoning acceptance remains open.

## Unreleased — director tool scope (2026-11-07)

- Added durable optional allowed_tools constraints to coding guidance, HTTP/MCP and PLAY v4. Task constraints intersect across guidance revisions and survive worker replacement. Catalog filtering and dispatch denial prevent stale tool requests from bypassing the scope; an empty list permits no executor tools. Required evidence must remain achievable. This is native Hub work, not additional APC reuse.
- 68 focused tests passed. Real Engine source interpretation with recorded GPT correction matched 12/12 contract cases in 21.34 seconds using only source-reading tools; it returned Markdown instead of requested JSON and remains waiting_review. Automatic two-way feedback/public deployment is not yet accepted.

- Director feedback now includes exact observed source excerpts separately from recent action summaries, with action IDs, range/offset coordinates, excerpt hashes and explicit omission manifests. Shared by PLAY and MCP get_task; no extra APC source copied. Task tool constraints are also included in model guidance packets.

- 2026-11-07: Independent correction attempt was stopped after repeated successful reads of unchanged ranges. Saved its actual Engine actions/events privately in independent-correction-loop.json; no semantic acceptance. Root cause in answer-stage dispatch: directed synthesis still advertised source tools, allowing it to reopen already-completed reading. Directed read-only synthesis now supplies an empty tool catalog; Guidance still dispatches required reads beforehand. Unresolved evidence must be returned for director review. Autonomous discovery retains its tools. This native Hub fix does not replace APC or prove automatic transport.

- Source-review continuation fix: a source-only director task may return a corrected draft using its recorded source evidence without being forced to execute a fresh action. It remains waiting_review, never semantically approved. This fixes the observed waiting_user result after three redundant synthesis attempts in revision 79. Required-source coverage and other execution-task completion checks remain enforced. Validation: 79 context/core tests passed in 43.56s before this continuation fix; 3 targeted director tests passed in 1.80s afterward. Automatic external feedback transport and autonomous semantic acceptance remain outstanding.


Unreleased — 2026-11-07: local source-review rejections now require exact draft and observed-source quotations before automatic rewriting. Ungrounded criticism preserves the candidate answer in waiting_review with an explicit unverified label and audit event instead of repeating synthesis. Quotation matching does not prove semantic correctness. Native Hub implementation; no APC source reused. Five focused review/control tests passed in 4.79s; live acceptance recorded separately.

Focused source answers with measured input contracts now honor an explicit human request to return a JSON array using the existing model adapter schema option in an answer-only stage. This constrains syntax, not semantic correctness; ordinary requests retain source navigation tools. One focused fixture passed in 0.60s. The preceding unconstrained actual run b359a7d434c3478fbf9079b5194416b0 reached the output limit after 38.38s and is not a pass.

Actual narrow Engine check: 12/12 source validator cases, complete JSON, 18.28s, one critic call and no rewrite loop. Candidate remains waiting_review because critic evidence was ungrounded; independent oracle comparison passed. No production restart or publication; broader acceptance remains open.


Unreleased — 2026-11-07: source reviewers may select exact inclusive source line anchors instead of reproducing code. The runtime resolves the quotation only inside delivered source ranges and still requires an exact draft quotation; range coverage does not prove semantic correctness. This avoids losing legitimate criticism because a small model mangles code or newline escaping. One focused review fixture passed (0.61s). Native Hub change, no APC code reused. Broad autonomous trial 6a2be3068e5643b193148bebf04af7b2 failed in 61.27s despite 15 observed source ranges: unsupported model-capability claims and a new backend instead of composing existing producers/consumers. Its local critic identified a real non-image branch error but provided a nonmatching quote. The trial remains a failure, not indexing acceptance.


Unreleased — 2026-11-07: broad source synthesis ranks task-matching implementation ranges ahead of incidental recent reads. Filename overlap is only a retrieval hint; measured contract/flow presence breaks ties. Budget trimming now drops the already-used filename map and duplicate derived contracts before dropping raw source. Source logs retain all ranges. Replaying failed task 6a2be3068e5643b193148bebf04af7b2 previously delivered only text_image.py, text-image.html/js and config.py (11 omitted); the corrected packet retains text_image.py, image_video.py and image_video_worker.py, preserving the producer/consumer/validator sources. This packet replay is not semantic acceptance. Two focused fixtures passed (0.62s). Native Hub changes, no APC source copied.

Unreleased — 2026-11-07: synthesis events now distinguish all observed reads from the exact source ranges delivered to the bounded model request (path, range, ref, omitted count). This makes missing-context diagnosis observable instead of treating a read count as delivery proof. Native Hub implementation; no new APC code reused.

Unreleased — 2026-11-07: the shared MCP/PLAY director contract now changes responsibility after a failed semantic correction: director owns synthesis and decisions; executor returns bounded source facts before concrete implementation steps. It explicitly checks route declarations, async readiness, field mapping and evidence for cleanup/retention. This is guidance, not a guarantee that the provider follows it or proof of automatic transport. One focused PLAY protocol test passed (0.23s). Native Hub change, no additional APC source reused.

### Unreleased — exact director evidence (2026-11-07)
- Code guidance now accepts evidence_only through HTTP/MCP and PLAY. The existing runner reads requested ranges and returns original excerpts without local-model rewriting, then waits for director review. Missing coverage and transport omissions remain explicit.
- Fast-index reference hashes are preserved in source feedback. This extends existing context/guidance; no additional APC code was copied.
- Validation: 20 focused tests passed; real isolated runner returned six ranges in 2.30 s with no model-start events. Independent comparison verified exact text and file hashes; Ollama reported no loaded models. Production deployment and automatic director round trip remain unverified.

### Unreleased — focused PLAY evidence delivery (2026-11-07)
- Exact-evidence PLAY steps now send one current-guidance source packet instead of duplicating raw result, compact excerpts and historical versions. Missing evidence is reported even when no source was returned.
- Director instructions point to existing candidate_patch for exact edits, avoiding unnecessary model rewriting. No new APC component.
- Fixed compact_result raising KeyError for valid source excerpts without total_lines.
- Validation: 55 existing bridge tests passed; a new current-scope/single-delivery regression passed after exposing and fixing the optional-total-lines crash; 16 model-context tests passed. These are fixture tests, not automatic live GPT acceptance.

### Unreleased — partial request-class detection (2026-11-07)
- Source contracts now compare syntactically valid excerpts with indexed class boundaries, explicitly report complete/partial/unknown, and supply the required full class range. Autonomous and directed instructions require completion before full-schema claims. Existing APC-independent fast index metadata is reused; no APC imports added.
- 11 source-contract tests passed. Actual Ember fast-index read 1–23 correctly reports partial; completing class 16–24 reveals omitted project_id. No model inference or Ember edits.

### 2026-11-07: Keep read-only mapping within the requested scope

The real autonomous runner task d0153d74eda2427198c8c8dd62c76f0e ended after 129.47 seconds with an unverified draft that proposed integration work despite a mapping-only objective. Shared source instructions incorrectly required change/test planning for every read-only investigation and a capability-contract table for every synthesis. These requirements are now conditional on the actual request; mapping asks for measured coverage, navigation and relationships. No APC code was imported for this fix. The first regression run found a source-budget regression (47 passed, 1 failed); synthesis instructions were shortened instead of weakening the evidence-budget assertion. Task 76966f004c074a3394f3c62207e39c3f is an actual runner diagnostic launched before that final prompt shortening; its outcome is pending. This is not production or semantic acceptance.

### 2026-11-07: Preserve measured index coverage in synthesis

Actual runner task 76966f004c074a3394f3c62207e39c3f returned an unverified draft after 84.59 seconds. It incorrectly called the 310-file index filenames-only and confused omitted packet entries with parser coverage. The synthesis packet discarded overview.coverage; it now carries measured_index (mode, total_files, coverage) separately from the bounded filename tree. This is a native shared Hub fix, not imported APC code. Qwen was unloaded after the trial.

The four exact follow-up ranges from task 08dfbeb2d76d4461975bf6bdcfc140bf revision40 were manually uploaded to the same GPT conversation. GPT read them and returned corrected source-cited defaults, image readiness, video polling and terminal/recovery states; it requested no additional ranges for that architectural proposal. It explicitly excluded runtime and automatic PLAY acceptance. This validates manual director review of raw runner evidence only, not unattended transport or independent local reasoning. Screenshot remains in the private audit directory.

### 2026-11-07: Preserve rejected drafts and diagnose gateway catalog

After three local source-review rejections, Engine previously saved its retry placeholder instead of the latest executor answer. This deprived task_answer and external feedback of the actual draft. Engine now retains that draft, records source_review_exhausted with the critic result and verified=false, and returns both under waiting_review. It does not turn critic rejection into success. Engine regression: 1 passed (39 deselected), 1.16s.

Gateway health now reports a fingerprint/count of its public tool input schemas and whether the source-guidance tool set is registered. No project contents, paths, tokens or credentials are exposed. This helps distinguish the loaded gateway catalog from a cached connector catalog. Six remote tests passed in 2.21s after correcting the SDK field name input_schema. This change is not yet loaded in production. No APC code was reused for these fixes.

Actual autonomous task c2e4b6a3c96e463aa71ebb271200b4fb ended waiting_review after 154.19s; semantic acceptance failed. The final critic questioned image/video conditioning but this alone does not establish a source contradiction. Qwen was unloaded after the run. No unchanged rerun was started.

Unreleased follow-up: mapping review receives measured coverage and follows the requested scope instead of imposing a feature-design check. One focused regression passed. Real autonomous map trial e5ff40b10c0b4d719b78f8142a41f0ac remains unaccepted: correct coverage totals, incomplete subsystem navigation and incorrect file references. See VALIDATION for actual evidence and packet omissions. Native Hub, no additional APC reuse.

### Unreleased — full agent shutdown
- Added shared lifecycle shutdown through Settings, the desktop tray and MCP `agent_shutdown`. Stops task scheduling, active tasks, owned terminal sessions and downloads; verifies unloading Hub-managed Ollama models before closing the desktop and requesting graceful server exit. Existing lifespan cleanup stops the owned relay and MCP gateway. Shared Ollama is preserved.
- New work is rejected during shutdown. Inference remains disabled until explicit load. Stage failures are recorded in state/last-shutdown.json; an unload failure keeps the service available for diagnosis.
- Validation: two isolated lifecycle tests passed. Live desktop/service shutdown and public MCP deployment have not yet been verified.

- Added a separate administrator full-shutdown desktop launcher for stale/elevated Hub services. It freezes identified installation processes before terminating owned service children, disables automatic inference, verifies managed Ollama unload, and saves an explicit outcome. No executable-name-wide kill is used. This recovery shutdown may interrupt in-flight work; it does not claim tasks completed.

### Director onboarding packet (in progress)
Added project_brief shared by HTTP, local tools and MCP: measured map, original hashed opening sources and optional task search; no local inference or Git dependency. Native Hub addition; no new APC source imported. Two focused tests passed in 1.30s. Real ToolRunner packet 2696eaec7bfa44c08a62b99df46878aa returned 310 files / 1689 Python symbols, and three opening-source ranges verified against disk hashes and lines. This is adapter evidence; fresh GPT review and live transport acceptance remain pending.

### Fresh director conversation evidence
GPT in new conversation 6aef7bc6-2348-83ed-9872-a7389d4c9b7a read the actual project_brief attachment and correctly identified the standalone studio and measured parser limits. It requested four source ranges. Actual isolated Engine task 6ba47bcda6dd46f3b49c48f03236a8f4 returned them in 1.42s without model inference; task remained waiting_review. One source was omitted by the bounded feedback packet. Added task_source (HTTP/MCP) to retrieve an observed source action without rereading/rerunning and preserved total_lines. All four source hashes and requested line texts checked against disk, returned to GPT for review. Six source-feedback tests passed in 0.07s. Transport here is manual relay; unattended PLAY/MCP remains unproven. No new APC code reused.

- Directed source requests now install source requirements before enqueueing,
  avoiding the submit/guide race and local interpretation of retrieval requests.
  Added MCP request_sources over the shared HTTP route. A focused API test passed
  for pre-enqueue guidance, idempotent retry and conflicting payload rejection.
  Deployment and external connector discovery still require live verification.

- Added deterministic PLAY context_read for map/search/relations using the existing
  runner and selected index. It cannot dispatch shell or edits, and never infers a
  development request from indexing. Added retrieval metadata receipts.
- Focused context-read validation passed; real isolated Engine map-only task
  returned in 0.76s without local inference. Automated live PLAY remains pending.


### 2026-11-07 PLAY objective conversation continuity
Live mapping acceptance exposed that starting a bounded objective created a second local chat for an already linked GPT conversation. Sending failed at the ownership check before composer submission. Start now reuses the linked local chat, rejects cross-project reuse, and includes the current PLAY protocol. Focused fixture covers same-chat continuation and project isolation; live acceptance still pending. No Ember Video services or media execution are required for indexing.

Live PLAY GPT requested context_read brief with a wider read-tool allowlist. Guidance now intersects that list with the single selected tool; explicit exclusion still rejects. Two focused tests passed. A rejected pre-dispatch guidance step now becomes failed rather than leaving a queued orphan. Initial live attempt executed no tools; acceptance continues after reload.

2026-11-07 live PLAY loop completed in linked chat e249a777ce6d46bbb6a28bf2820991b1: GPT requested brief, related metadata, then four hashed source ranges; local runner returned results automatically and GPT produced a source-backed map. Tasks 973b29dbce5942679acfac676933a125, 06dd978fe882467fb6c70b4f33510aa5, 6a75df94c60249af9765dbb7ffefc5a8. No local inference or project mutation requested. Evidence: play-map-runner-evidence.json and play-map-director-final.txt in the recovery audit directory (not committed). First two steps also recorded an unnecessary scope-rejected project_context bootstrap; deterministic context_read now skips that bootstrap. This final cleanup still awaits normal deployment. MCP direct retrieval was observed earlier; full release/publication remains pending.


### 2026-11-07 direct MCP mapping acceptance
In the connected GPT conversation, three actual MCP calls completed: project_context, context_search (project storage/versioning), context_expand (ember_video/projects.py lines 120-206). Server context_access receipts confirm all three HTTP-backed calls; GPT described save/revision/current/history behavior and explicitly separated source verification from runtime execution. No Git access, media execution or local inference was requested. Receipt evidence is stored outside the repository at E:/AI/audits/recovery-directed-20261107/mcp-map-access-receipts.json. PLAY separately completed brief -> related -> exact source -> director review automatically. All five returned PLAY source hashes independently match current files. New convenience MCP wrappers may remain absent from existing client catalogs; the existing direct context tools were the tested route. Publication and the final bootstrap cleanup deployment remain pending.

### Supervised execute-return-review contract — 2026-11-07 (Unreleased)
The shared MCP/PLAY director instructions explicitly require one bounded step, recorded output, director acceptance or exact correction, then the next step. Director disconnection must preserve pending review rather than silently enabling autonomous work. Ordinary director review is distinct from human approval. Deterministic map/source/patch paths enforce their existing waiting_review boundary; this wording change alone does not establish strict execution enforcement for every generic tool or deploy updated instructions into an already connected chat. Native Hub change; no APC code imported.

### Unreleased — SelfDevelop and generic MCP setup
- Added persistent director/executor SelfDevelop sessions and scoped steps using existing guidance and task runner; external review gates subsequent steps.
- Exposed shared OAuth MCP setup for additional compatible AI clients without falsely marking provider connections active.
- MCP chat reads now include saved correspondence alongside tasks.
- Full control-plane restart/rollback and live provider compatibility remain unverified/incomplete.

## Unreleased — OmniRoute source review, 2026-11-07

- Downloaded and inspected pinned upstream source; recorded selective reuse decisions and source hashes. Preserved MIT notice and extracted 72 unique provider metadata entries as a documentation seed. No upstream executable code integrated; additional connections and Work Delegation are not claimed complete.

## Unreleased — native delegation and provider cards
- Added durable director/worker proposals, dependency review gates, API proposal batches, same-chat records and exact-instruction local dispatch. UI and MCP share stored profiles.
- Provider profiles now use visual cards with identity marks, transport/model labels and edit controls. API-only fields are hidden for other transports. Connection status is explicitly unverified, not inferred from a saved profile.
- Shared UI HTTP handling now reports status/route for non-JSON responses rather than leaking a JSON parser error or raw server response.
- Fixed the isolated QA server bootstrap (outside product source) to initialize BridgeController; missing test initialization caused the reported HTTP 500. Production was not restarted.
- Development validation and remaining external-client acceptance are recorded in VALIDATION.md; no complete multi-provider release claimed.


## Unreleased — APC/SelfDevelop source audit

Added a source-grounded APC integration plan and reconciled historical manifest checkpoints with current supervised mapping evidence. Verified 24/24 pinned source hashes. No new APC executable code copied. A fresh GPT/MCP trial exposed a stale tool catalog and an incorrect free-form dispatch while the model was unloaded; these failures are retained, not reported as acceptance.

### SelfDevelop pause checkpoint (Unreleased, 2026-11-07)

- Saved the APC source audit and real MCP-directed candidate repair handoff before user-requested shutdown. Candidate revision 4 remains isolated and unaccepted; no production source promotion or Git publication.
- Recorded actual runs: revision 1, 52 passed/1 failed; revision 4, 8 passed/1 failed, both with outdated MCP-fixture signatures. Full control-plane activation/recovery remains outstanding.


## Unreleased — 2026-11-08: SelfDevelop exact commands

Added selfdevelop_command (MCP) and POST /api/selfdevelop/{chat_id}/command. The director supplies one explicit command, shell and timeout in an existing SelfDevelop chat. The local task runner executes it without local-model rewriting, records the action/output, and waits for director review. Reused request IDs return the original task; conflicting content is rejected. Pending/failed commands are not automatically replayed. Guidance is validated before new task creation; unresolved SelfDevelop turns block orphan followups. Same-task request_changes accepts waiting_user while preserving revision and uncertain-action guards.

Validation: recovery/guidance suite 28 passed at isolated candidate revision 1; six exact-command tests passed at revision 4, including real PowerShell execution through Engine with model calls forbidden. After user-authorized one-time bootstrap and service restart, live task 90fb9378e5214734963d433f8465048a executed one run_shell and returned SELFDEVELOP_LIVE_EXACT_COMMAND_OK; evidence was inspected through MCP. The new command was submitted via the authenticated local API because this chat cached the earlier MCP tool list. A fresh MCP tool-list/session is needed to expose selfdevelop_command to this client.

Limitations: this is not full autonomous SelfDevelop acceptance. Automatic control-plane deployment, rollback/restart recovery and corrected-command retry remain incomplete. Image transfer and Desktop shortcut repair remain pending. Preserve the current worktree and review changes before Git publication.


## Unreleased — 2026-11-08: correction of exact commands

Added selfdevelop_command_correct and POST /api/selfdevelop/{chat_id}/command/correct. A director can submit a corrected command for the current waiting_user/waiting_review task with an exact task revision, stable correction ID and reason. Original goal and previous actions remain intact. Atomic event/queue update records prior action IDs so only the new command runs; uncertain pending effects and stale revisions are rejected. Timeout accepts 1..180 seconds to match the existing executor.

Validation: candidate revision 5 passed all eight command tests, including real Engine/PowerShell failure (exit 7), same-task correction, successful new output, no model calls, idempotency and pending-action rejection. The live agent installed the four changed files using base-hash checks and backups under E:/AI/audits/selfdevelop-correction-v5. Read-back hashes matched the candidate. Automatic scheduling of restart was rejected by approval review with blocked by policy; no retry or bypass was attempted. Live correction acceptance awaits user restart. Full autonomous self-upgrade/recovery remains incomplete.


## Unreleased — 2026-11-08: reject syntactically broken self-updates

Corrected a malformed app.py route introduced in revision5. The earlier eight command tests did not import app.py and were insufficient evidence of server startup; the failed deployment was rolled back with user approval. Exact candidate patches now reject malformed Python before publishing a revision; candidate test certification parses every Python source, including modules outside selected tests. Candidate revision6 passed 39 tests including app import, actual command execution/correction, and syntax gate regressions. Agent installs eight reviewed files after all-source parse and hash checks, with backups. Live correction route awaits normal service restart; full control-plane automatic deployment/rollback is still incomplete. Desktop English Start and Stop All Services links were created/read back through agent actions; shutdown was not executed by the director.


## Unreleased — SelfDevelop supervisor, 2026-11-08

- Added independent staged Hub/MCP updates with source hashes, rollback copies, durable status, task-admission gate, and prepare/activate/status MCP routes.
- Corrected Windows venv launcher versus runtime process identification and bound-socket status handling; health still requires owned processes and successful HTTP responses.
- Local agent installed seven checked files with backup at the local audit location. No production restart performed in this installation.
- Validation: 10 supervisor tests passed (including real isolated startup and intentional startup-failure recovery); 18 API/command/review tests passed. Production self-upgrade and autonomous-model acceptance remain pending. No completed release claimed.


Unreleased 2026-11-08: compact self-repair worker guidance without weakening stale-response detection. Six targeted fixture tests passed; installed by local runner, pending reload and real-model acceptance.


## Unreleased — Mellow Guard naming, 2026-11-08

Named the independent control-plane supervisor Mellow Guard at the user request. Documentation-only naming update; no restart or activation performed.


## Unreleased ? Mellow Guard live activation, 2026-11-08

Corrected stale SelfDevelop capability status and named its supervisor Mellow Guard. Explicitly report autonomous_development_verified=false. Local agent applied the patch; nine focused status/recovery tests and two updated session-contract checks passed. Mellow Guard then activated the four changed files, restarted Hub/MCP, returned ACTIVE_VERIFIED and external MCP reconnected. The previous negative restart-capability assertion was intentionally updated; other session/idempotency/review checks remained.


### SelfDevelop review safeguards ? 2026-11-08 (Unreleased)
A real Qwen Coder 7B trial fixed timeout validation but removed existing shell/command guards despite passing 15 scoped tests. Director review rejected that patch. A subsequent model correction returned unchanged source. The coding-worker instruction now explicitly preserves existing guards and requires reviewing unintended deletions; a targeted regression covers invalid shells, blank commands and oversized commands. These are risk reductions, not a guarantee of model correctness or proof of autonomous self-development. The final correction is director-authored and agent-applied in a candidate; production activation remains pending. Candidate regression: 22 tests passed in 10.13 seconds, including preservation of all three command guards.


Unreleased 2026-11-08: coding-worker packets now include the latest exact-command correction reason and request identity, without executable command payloads, while retaining the original objective. Previously the exact-command correction was recorded but omitted from the worker packet. A focused transport regression verifies latest-reason delivery; real-model correction acceptance remains pending.

Deployment metadata: runtime/package version remains 0.15.3 because the installed updater treats every pyproject edit as an environment replacement. No dependencies were changed.

Unreleased — 2026-11-10: Added desktop MCP Start/Stop/Restart/Status controls with serialized durable manual stop and exact process ownership. Recovery checks SSH reachability, reports IPv4 Duplicate conflict, preserves relay restart budget while unreachable, and checks post-launch survival. Real Stop/Start restored local services; remote acceptance blocked by Ethernet static IPv4 collision. See docs/MCP-SERVICE-CONTROL.md. No reboot acceptance claimed.


2026-11-10 follow-up: Owner approved Ethernet DHCP after confirmed Duplicate static IPv4. Prior configuration backed up locally. New preferred DHCP lease acquired; next automatic scheduled run restored relay (LastTaskResult 0), and real remote MCP model_memory_status succeeded. Model was unloaded; no inference or full reboot test claimed. Installed Start/Stop/Restart/Status shortcuts; Stop/Start exercised. Changes remain Unreleased alongside unrelated concurrent work.



## Unreleased - Fara browser adapter
Native Fara computer_use JSON tool calls and normalized1000 coordinates use existing current-observation DOM matching, tool permissions and completion evidence gates. UI and MCP share browser_driver=fara. Local runtime uses vision GPU plus16/65 layers; remaining weights inRAM. Same synthetic image improved44.391s to35.703s (one sample each); not a browser benchmark. Native adapter tests and ZikZak connection acceptance pending. No success claimed for browser autonomy. Runtime rollback: fara27-local/manage.py rollback and restore browser_driver=ui_tars through shared settings.

Fara live acceptance attempt1 stopped before mutation: first inference2601input/118output95.734s, rawXML parser rejected output. Added standard structured tool_calls handling, proper system/user role separation,160outputtoken cap and cancellation recheck. ZikZok OAuth remains expired; no connection success claimed.

Measured native transport fault: Fara emitted one correct Social-networks click JSON but repeated opening tool_call instead of closing tag. Parser now accepts only that exact single-object variant, rejects multiple objects, and requests constrained JSON to eliminate commentary/XML overhead. Prior attempts remain failed autonomous acceptance; no OAuth mutation performed.

Live Fara attempt3 reached Social networks, connectchannel, Googleaccount and unverifiedapp page, then selected Backtosafety rather thanContinue. Added boundedDOMlabel/normalizedcenter feedback, required intendedclicklabel and deterministiclabel-match gate, plus existing guardedhistoryback. This is a measured failure, not a successful ZikZokconnection.


Unreleased — 2026-11-12 browser budget repair: shared visual-runner preflight and diagnostics now reserve the same output limit as the dispatched model profile (Fara 160; default 512). Real attempt 41024203 stopped before inference because estimated input 3810 plus the obsolete 512 reserve exceeded 4096. Input accounting remains estimated, including unchanged image bound and margin; no context increase or requirement truncation. Focused checks and renewed autonomous browser acceptance pending.


Unreleased — 2026-11-12 Fara runtime grammar repair: express each action as a complete exclusive schema branch with required arguments. Previous sibling properties/oneOf allowed a left_click without coordinates in live runtime; adapter blocked it before input. Prompt now consistently requests plain JSON. No browser acceptance claimed; exact runtime read-only probe required before activation.

Runtime schema probe produced complete Social Networks click in66.109seconds (3208input/42output), but leading decorative arrow caused exact-label rejection. Normalize leading Unicode symbols consistently in displayed hints and comparison; retain actual text and reject different controls. Probe did not dispatch.


Unreleased — 2026-11-12 live correction repair: pass consumed task guidance in runner-owned structured metadata to visual planning and completion assessment. Previously splitting system policy at historical continuity omitted later live corrections despite acknowledgement. Preserve current task scope, revision dispatch fence, and historical evidence exclusion. Failure observed in69e4f7d; Alex target correction requires renewed live acceptance.


Unreleased — 2026-11-12 browser recovery: when post-click capture fails, reconcile a later coherent changed destination against the exact pre-action observation ID, requiring same tab/frame and newer capture. Same/unknown origin remains blocked; transition never means task completion. Live327044 selected Alex correctly but became stuck after capture error; model also proposed the wrong cancel control (blocked). Add explicit Hebrew/Russian navigation label meanings to Fara instructions; this is guidance, not a proven general reasoning fix. New live acceptance pending.


Unreleased — 2026-11-12 transition reconciliation correction: compare attached late post-action and subsequent coherent observations to the exact PRE-action source, never the already changed post-action baseline. Require newer same-tab/frame evidence. Keep completion unverified until separate acceptance. Visual runner observes unresolved effects before spending inference on stale pre-action state. Validate on archived real tasks without replay before new login.


Unreleased — 2026-11-12 terminal verification boundary: a fresh short success receipt without actionable form controls routes to existing browser_assess BEFORE another model action. Shared dispatch blocks further writes/navigation at that boundary. Existing negative/stale/freshness/entity checks remain required; generic receipts with no target identity stop for review rather than fabricate completion. No repeated OAuth necessary. Actual channel connection was independently verified; terminal regression live verification pending.

Terminal boundary uses existing local semantic assessment for visual drivers to check the whole objective before completion, preserving entity/freshness checks. Other drivers conservatively stop for independent verification. No generic success keyword alone completes a multi-step goal.

Default/Ollama browser path uses the same selected model with structured output for whole-objective terminal assessment. Visual Fara/UI-TARS keep their existing verifier. No additional inference occurs on ordinary steps; only at a fresh terminal boundary. Entity-less receipts remain unverified.


## Unreleased — Action Routes (2026-11-12)
Added reusable Action Routes candidate: visual steps, parameterized instructions, evidence links, user screenshot references, explicit scope sharing, revision conflict protection, local-agent/MCP parity and existing-runner launch. Validation and deployment pending; no autonomous browser reliability claim.

Action Routes image validation also exposed unclosed FileLibrary SQLite connections on Windows; connections now close deterministically after each transaction.

Action Routes candidate passed 21 focused tests (4.94 seconds). Live UI verification exposed missing static allowlist entries; fixed explicitly. Live editor and task-runner acceptance still pending.
## 2026-11-13: Guard provenance report and diagnostic error classification
Guard provenance is shown independently of observed Hub service readiness in all local status reports. Probe failures include diagnostic coverage rather than declaring service outages. Authenticated local Guard MCP ExceptionGroup errors now expose only nested error type names (e.g. MCPError), never credentials or raw exception text. Guard no-argument status remains unsupported by installed standalone Guard; use explicit service_id='hub'. Updates 3077e3863f8f4efb85d1ddf3f478293b and 11d51d262d314651958f635279e23ae6 both ACTIVE_VERIFIED. Focused checks: 16 passed and 12 passed. Remote /health 503 remains intermittent and cannot be claimed fixed; in independent live probes it returned 200 twice but failed in later system scan. ChatGPT new-client automatic discovery is not externally verified.
## 2026-11-13: Public health 503 event-loop deadlock correction
Fixed the real self-induced public health 503 during deterministic status chat requests. Gateway health now probes the lightweight, identity-validated Hub home page rather than transferring the full OpenAPI schema. Most importantly, async Hub chat message endpoint offloads only deterministic system-health collection via asyncio.to_thread so public Gateway /health can call Hub while collection is active. Existing normal chat routing, status result schema and failure semantics preserved. Candidate eed493ac83fd4c998bf0a2d173f97a75 revision1: 10/10 tests passed, release 9a557bbaa98748948c36152af099a355 ACTIVE_VERIFIED. Candidate d16971b45000477c9b24417da4dd8e27 revision2: 15/15 tests passed, release 9137b9b502a14c6a8f3487d48e8f522f ACTIVE_VERIFIED. No service setting or SSH transport changes.
## 0.29.0 — cross-chat task handoff — 2026-12-04

Added authenticated MCP prepare, accept and cancel tools for chat task handoff. Hub tasks move between chats in one SQLite transaction with the same task IDs, state, revisions and event history. Project-index tasks use a project-local adapter to transfer the owner and file claim together; MellowYak's adapter rejects stale revisions and unauthorized or expired capabilities. Acceptance is idempotent. Pending actions and active writers block transfer. A lost token can be cancelled by the source and prepared again. SelfDevelop status now reports an absent session clearly; attempting to start with a key already bound to another project returns a specific blocker.

Validation: focused Hub, isolated MellowYak adapter, conversation/API and SelfDevelop regression tests passed (37 tests). Live MCP calls and service restart are reported separately in VALIDATION.md. Projects without a compatible task-index adapter can transfer Hub tasks but not external file claims. The project-index CLI's owner string is a local coordination field, not an OS security boundary.

- V2 development: explicitly approved expiring MCP pull handoff for an inspected independent review preview; no copying full evidence, no automatic remote session or message sending.

## 0.32.0rc3 (integrated preview)
S1-S3 merged. Independent approved MCP evidence retrieval and advisory return, owner UI confirmation, current advisory projection, lifecycle/history UI. No automated remote session, no new continuation authorization. Live remote acceptance remains pending.

## 0.32.0rc4 (source candidate)

- Independent per-chat supervisors may monitor concurrently; shared automatic browser delivery remains an exclusive, explicitly authorized lane.
- Added supervisor listing, pause, resume, cancellation, archival deletion and versioned step editing, wired to the authenticated Hub API, MCP and existing UI.
- Cancellation/deletion preserves underlying tasks and historical plan/evidence records. Plan edits preserve the original goal, constraints and final acceptance criteria, pause supervision, revoke obsolete review grants and disable automatic feedback until explicitly reconfigured.
- The existing scheduler evaluates all active independent supervisors before considering browser delivery.
- Focused two-chat real-SQLite acceptance passed. Installation, live GUI and independent remote review delivery are not yet verified for RC4.

## 0.32.0rc5 (source candidate)

- Shared browser feedback is reserved only by an actual pending delivery, not by enabling a supervisor. Multiple chats may independently opt in with the existing exact conversation binding and consent.
- With multiple opted-in objectives, only the already selected and bound browser chat is eligible. The controller does not switch between competing tabs automatically.
- Pending or uncertain delivery still fences the shared browser; all existing continuation, consent and receipt checks remain.
- Targeted suite: 44 passed in 25.37s. No live remote delivery acceptance yet.

## 0.32.0rc6 (source candidate)

Explicit local owner feedback-only browser binding for an existing MCP chat. No change of transport, send consent, or continuation gate. 11 focused tests passed; live browser binding not yet observed.

## 0.32.0rc7

- Fix supervisor UI initialization after shell nests the schedules control. The supervisor button is directly below New chat. No permission or delivery changes.

## 0.32.0rc8

- Add explicit owner-confirmed status-only advisory to the already bound MCP conversation using the existing exact-turn browser send and observed receipt. Not automatic continuation.

## 0.32.0rc9

- MCP lifecycle restore recovers a user-deleted supervisor to paused with its original task, plan and evidence. Resume and new feedback authorization remain separate explicit operations.

## 0.32.0rc10

- Compact MCP proposal registration for caller-interpreted natural-language requests; the server supplies exact saved goal, ordered step IDs and dependencies, and existing evidence validation. No local inference or automatic delivery.

## 0.32.0rc11

- Read-only MCP supervisor connection reconciliation against the existing exact saved link and browser target inventory. No browser navigation or permission changes.

## 0.32.0rc12

- Add informational MCP advisory pull and explicit acknowledgment on the existing supervisor record, with deterministic advisory digest and stale-receipt rejection. Existing browser delivery and authorization gates are unchanged.

## 0.32.0rc13

- Exact target selection rejects ambiguous saved tabs and unresolved pending messages; opening a saved conversation never selects an unrelated newly opened tab. Add one read-only multi-supervisor connection inventory with separate historical receipt fields.

## 0.32.0rc14

- Bound native browser open IPC and CDP refresh, reuse returned inventory, retain exact new target identity and expose setup phase on timeout. No automatic repeat of a failed opening or uncertain submission.

## 0.32.0rc15

- Failed PLAY bootstrap without a task cannot enter task feedback or submit a draft during reconciliation. Invalid task phase is stopped without altering outbound evidence. Distinguish bootstrap connection, observation, send and receipt phases.

## 0.32.0rc16

- Persist exact outbound browser target and instance before composer input, reject changes before submission, and record send failure stage. Legacy uncertain bootstrap with missing target is not automatically reconciled against another tab.

RC16 acceptance correction: restore original acceptance tests; verify current URL via existing observation before composer fill and submission.
## Unreleased - protected Stage 4.3 advisory delivery

- Require a live exact owner consent match and a separate one-use elevated OwnerBroker approval for each supervisor browser advisory. Bind the approval to chat, task, reply, URL, connector identity, supervisor revision, policy revision and consent revision. Recheck consent at send time. A full permission tier does not bypass this approval. The compatible Hub and broker are deployed; desktop launch passed. Two-session advisory delivery awaits the owner's acceptance test.

## 0.32.0rc16 - 2026-12-07 (Stage 4.4 scoped MCP status)

- Return bounded supervisor status through `execution_supervisor_authorized_status` only for the authenticated connector and exact owner-paired chat/URL. The response does not send a browser message or authorize continuation. Periodic observation does not dispatch status.
- Correct the inherited release fixture that expected an automatic periodic send. Guard Candidate revision 27 passed its pinned 15/15 gate and update `b3e4daadb8d3471daa2bda9a3b9427a7` reached `ACTIVE_VERIFIED`.
- A live ChatGPT MCP call after plugin refresh returned authenticated and consent-matched status. The source task was paused, so its advisory was null; browser status delivery and automatic continuation were not tested.

## Stage 5 source milestone - 2026-12-07

- Run existing local evidence monitoring independently of the PLAY watcher and engine jobs. Prevent premature completion/advisory suppression while work or an unresolved effect remains. Preserve all Stage 4 authorization boundaries and existing version metadata.

## Unreleased - Stage 6 advisory profiles

- Reusable persisted advisory templates, per-supervisor snapshots, natural-language MCP registration and management, exact saved target resolution and repeated candidate-test evidence hints. No new delivery or execution authority.
## Unreleased — Supervisor V2 Stage 6 session interface

- Added read-only MCP session status with the saved worker identity, objective, profile snapshot, lifecycle, connection and provider capabilities. No remote ChatGPT reviewer session is claimed.
- Added an idempotent MCP provisioning adapter that reuses an unfinished supervisor and delegates new objectives to the existing concrete-plan admission gate. Added one MCP review entry point that reuses a current local annotation or uses the existing local review/user-initiated ChatGPT preview path.
- Focused source check: one session/provision test passed; Python syntax check passed. Guard Candidate 30 passed its exact 1/1 test and update `ab26106a5d5b4413bf84b4bce2b62b8f` reached `ACTIVE_VERIFIED`. Independent remote session creation, unattended AI review, live feedback delivery and final Stage 6 acceptance remain open.
- Local automatic semantic review can now inspect completed evidence while a task or PLAY is active. Review inference uses a separate lock, waits for an occupied model resource, rejects stale evidence, and suppresses next-step suggestions while work is active. Current structured review is included in MCP advisory pull. Existing consent, paused-state and feedback gates remain unchanged.
- Guard update `a238517a42774119a2fa503e74edb667` activated this revision with `ACTIVE_VERIFIED`; installed runtime hashes and Hub health were verified. The existing partial-progress advisory was read from the live authenticated Hub. Live model inference during active work and independent ChatGPT chat creation remain separate acceptance work.

## Unreleased - Stage 6 live acceptance correction

- Fixed missing `review_status` import in the `review-now` route. Mandatory Guard regression passed 1/1; exact update `8cf43b035e0d4f2dae23a5506a3600ba` ACTIVE_VERIFIED. Live MCP provisioning and deterministic active-work advisory passed. Live active-work model inference and independent owner-confirmed remote review/delivery remain unverified.
## Unreleased - Stage 6 evidence binding

- Reject metadata-only criteria, match exact tool arguments and action IDs, prevent implicit cross-step action reuse, and evaluate dependent steps only after prerequisites pass. Historical records are unchanged.
## Unreleased - local QR enrollment for remote owner review

- Show a local-only QR code in the protected OwnerControl enrollment window so the owner can scan the authenticator entry. The one-time setup key is not displayed in chat or sent to a QR service. The existing owner upgrade path keeps protected configuration and rollback.
- Accept the exact owner-upgraded client hash in Hub while retaining prior reviewed hashes for rollback. Bind the public owner approval form to a gateway-signed ticket proof because the public relay removes browser provenance headers; explicit foreign origins and cross-site Fetch Metadata remain rejected.

### RC18 ? Stage 1 linked-chat activity

Observation-only worker/reviewer activity for exact linked open pages on the existing connected browser; separate local task status and remote generation status. No selection, navigation or send authority. Missing or ambiguous pages are unknown. Focused monitor suite: 11 passed; deployment and live two-chat observation not yet verified.

### RC19 ? Stage 2 reporting integration

Read-only report intake from exact linked unselected MCP workers, existing task/plan/reply identity and persisted duplicate advisory prevention. Missing-report readiness uses independent idle-turn observations and local idle threshold. Status-only sending retains the existing explicit owner-confirmed route; no unattended send or continuation authority added. Pending status receipt collection retains existing selected-tab path. Focused monitoring/status tests: 21 passed; full live two-chat acceptance deferred to final integration.

### RC20 ? Stage 2 bounded automatic status requests

The authenticated local owner may explicitly enable or revoke a dedicated status-only grant for the current exact MCP objective. The existing monitor connects status_due to the existing bound-worker send lane, rechecking exact idle turn, local activity, task identity, budget and duplicate receipt/attempt fences. No automatic continuation authority, automatic tab navigation or live grant activation. EN/HE/RU UI controls use the existing locale catalog. 23 focused monitoring/status tests passed. Full live two-chat acceptance remains deferred.

### RC21 ? Stage 3 approved evidence delivery

The existing supervisor monitor schedules delivery of the exact independently protected-owner-approved evidence packet. Fresh exact idle worker and reviewer observations and current report/packet identity are required; the existing sender rechecks the approval, reserves the delivery and observes the receipt. Only an already-open uniquely matched reviewer tab can be selected automatically, never a new tab or unrelated context. Unapproved, stale, expired, busy, blocked or uncertain deliveries remain unsent. Separate protected exact-packet share approval remains required; no new grant or execution authority. EN/HE/RU workflow distinguishes a prepared preview from an approved packet waiting for delivery. Focused source tests 18/18; final live two-chat acceptance deferred.

### RC22 ? Stage 4 task lifecycle

Current worker reports must match the independently observed exact idle turn. Busy, blocked, newer or inconsistent observations prevent premature completion; pending review/effects prevent new feedback. Verified completion uses the existing deterministic verifier and required independent review gate, records exact terminal identity in the supervisor document and exposes it via the existing advisory readback. Stop, owner approval and existing continuation authority remain unchanged. Initial focused run 38/39 passed; inconsistent synthetic same-turn ID fixture corrected to assert rejection and matched acceptance; affected monitoring suite 14/14 passed. No live acceptance or new remote grants.

### RC23 - Stage 5 product integration

Existing workspace presents independent worker/reviewer browser and MCP activity, distinct review delivery receipt and reply, verified steps, missing criteria and current-objective terminal evidence. List projection excludes packet contents, credentials and stale plan delivery. Existing UI actions conservatively reflect active and blocked states; server-side authority and consent unchanged. 37 localized keys in EN/HE/RU and embedded catalog parity. Initial focused run 17/18; PowerShell Unicode transport defect corrected in source and all three browser language fixtures passed; 15 monitoring tests previously passed unchanged. No live grants or messages. Final live two-chat acceptance remains Stage 6.

### RC24 - final integration report fence

Explicit remote-feedback supervision requires the first exact worker report before terminal verification; stale reverse binding cannot qualify. Local-only evidence verification remains supported. Focused source tests: 41/41 passed, task 87961969824e4c958364baa93c2c7774, action db81e70a58fc45739eab0280812295c6, exit 0. Current integration chat has no saved conversation URL, session not_configured, and independent owner verifier reports owner_verified=false. Live two-chat acceptance of the December 8 extension has NOT_RUN status; no status grant, protected share approval, real receipt or reviewer reply fabricated. Existing selected exact bound send lane and owner gates remain unchanged. This is a release candidate, not final 0.32.0 acceptance.

### Stage 7 - Reviewer selection (0.32.0rc25)

Automatic reviewer creation before worker linking, saved reviewer selection and exact URL/local-ID attachment reuse the existing reviewer session, browser bridge, and MCP/API routes. Existing reciprocal worker identity and protected owner approval remain required for evidence delivery. Localized workspace supports English, Hebrew, and Russian. Focused source verification: 27 passed (37.25s), including isolated browser fixtures; no live remote reviewer exchange or customer acceptance claimed.

### RC26 - Stage 8 reviewer receipt binding repair (post-Stage 7 acceptance)

- Live RC25 acceptance reported a sent bootstrap and received acknowledgment with no saved reviewer URL. Preserve the actual receipt before resolving the final URL and reconcile only the original recorded browser target and exact bootstrap receipt. Do not create a second chat or resend a delivered bootstrap. Owner approval and worker identity requirements remain unchanged.

### RC27 - Stage 8 durable reviewer linking

- Persist the final conversation URL at the exact submitted-message transition using the original browser target and instance, not only at initial delivery.
- An explicitly selected existing reviewer URL can recover the same delivered bootstrap after browser restart, requiring its original receipt and message. No duplicate reviewer or send; existing identity and owner gates remain unchanged.

### RC28 - Stage 8 persisted reviewer association and reconnect

- Save the verified reciprocal reviewer locator to its supervisor record before opening the saved conversation. Live readiness still requires observation of the original receipt and reply.
- Reconnect the exact saved URL when the local chat is already selected. Preserve the association and connection status on observation failure. Owner approval and worker identity requirements remain unchanged.

### RC29 - Stage 8 dual conversation identity evidence

- Existing MCP correspondence accepts the bounded identity-only JSON reply and exposes its candidate locator; actual supplied client metadata or a reciprocal browser binding remains necessary to establish identity. No model assertion grants permission or authorizes execution.
- Reviewer bootstrap asks for identity JSON; old delivered bootstraps remain recoverable. Compare the reported identity with the exact observed reviewer URL and receipt before readiness.
- Browser-owned CDP inventory returns locators and instance independently of renderer readiness; isolate unavailable renderers instead of losing every tab. Both identities are exposed through the existing supervisor session contract, independent of UI.

Deployment: 2026-12-09, Guard `ACTIVE_VERIFIED`, update `99c50c991ecb444ab8a8b61d5a5e6dcb`. Source `711ac87e51094b9cd3e975a051c3e87431acf34c`; see [VALIDATION.md](VALIDATION.md) for deployment history, recovery and outstanding live two-chat acceptance.

## Release documentation convention

For every release or repair, append the version, date, added features, changed behavior, fixed defects, and known limitations to this changelog. Record actual build/deployment status, source commit, and evidence in VALIDATION.md. Preserve earlier entries; distinguish implemented code, active deployment, and customer acceptance. Do not claim unverified features as accepted.

### RC30 - Stage 9 internal browser lifecycle and independent observation

- Added exact embedded-browser target observation independent of the selected Qt tab and shared Playwright renderer. Reuses the fixed DOM state reader, bounds observations to linked URLs and rechecks browser instance and target after reading.
- Added background native tab opening with exact target receipt through the existing browser navigation operation; existing desktop launch can run without showing the window. Added explicit native tab display and guarded reload to existing MCP browser actions.
- Tab close verification uses browser-owned inventory, independent of renderer responsiveness. Existing owner policy, task scope, unsaved-work handling and protected reviewer delivery permissions remain unchanged.
- Background tab opening requires the updated desktop runtime. Navigation acknowledgments are not proof of completed loading; live acceptance remains separate.

### RC31 - Stage 10 identity exchange and exact worker connection (2026-12-09)

- Existing MCP synchronization, reviewer creation, observation and session responses expose a current reciprocal worker/reviewer identity pair. Late worker links are reflected without recreating the reviewer.
- Added explicit worker-connect operation: binds an actual user-authorized worker URL, starts the existing desktop runtime when needed, reuses an exact existing tab or opens a background tab once per request, and observes it without sending. External ChatGPT clients that do not expose their own URL still require an actual locator; opaque IDs are not URLs.
- The approved review preview now includes the paired identity in its existing context digest. Existing owner sharing and confirmation gates remain unchanged.
- Reload verification uses exact target, browser instance and changed document generation, independently of screenshot capture. Uncertain effects are not replayed.
- MCP synchronization returns the runtime version. Live acceptance and missing client metadata remain separate from code deployment.

### RC32 - Stage 10 recipient-bound MCP-only advisory exchange (2026-12-09)

- Extended the existing local-owner approved MCP handoff: select a distinct registered local reviewer ID in the same project, without a remote URL. The existing preview/revision/digest, short-lived grant and owner confirmation remain mandatory. A private invitation capability scopes fetch and submit; only its digest is persisted. Local identity is not proof of remote ChatGPT identity.
- The same external MCP fetch and submit operations accept the recipient ID and invitation. Session status exposes the local identity pair; confirmed review retains the recipient and advisory-only provenance. Browser-managed reviewer sessions cannot be converted through the local MCP approval route.
- Existing UI invitation panel supports recipient selection, with English, Hebrew and Russian labels. No remote messages, automatic execution or continuation are introduced. Connector schema refresh may be needed. Live two-chat acceptance remains separate.

### RC33 — Stage 11 partial foundation: reviewer intent and receipt provenance (2026-12-09)

- Persist bounded advisory intent against the original saved request and exact task/plan, with idempotent operation ID and conflict rejection. Include the instruction in the review preview digest.
- Existing owner-approved RC32 invitations now carry a stable delivery record. Explicit recipient-capability ACK is separate from server receipt of a reply, owner confirmation, and worker receipt; no remote identity or execution authority is implied. Existing manual and browser flows remain.
- Session/workspace status exposes these records and reports missing per-conversation authentication and addressed provider turns. Automatic provisioning, inbox routing and autonomous resumption are not implemented on an unverified caller context. Existing protected owner approval remains mandatory. This is a partial stage, not a completed one-message autonomous workflow.

### RC34 - Stage 11 existing MCP receipt integration (2026-12-09)
- Existing supervisor workspace renders persisted MCP intent, outbound recipient acknowledgement and returned owner confirmation separately in English, Hebrew and Russian. No new transport, automatic wakeup or authorization.
- Deployed via Guard ACTIVE_VERIFIED; runtime 0.32.0rc34. Source tests 14/14 and Guard candidate UI tests 3/3. See VALIDATION.md for remaining limitations.

### RC35 - MCP confirmed-return receipt (2026-12-09)
- Existing advisory pull/ACK carries the exact confirmed return delivery and persists a caller receipt without claiming worker identity. Gateway requires a fresh observation by the same authenticated OAuth grant. Added localized receipt state. No new transport, permission or addressed turn capability.
- Guard ACTIVE_VERIFIED; runtime 0.32.0rc35. Source tests 17/17, Guard 11/11. Installed web UI visual panel observed; native desktop and live two-chat acceptance pending. See VALIDATION.md.

## RC47 deployment receipt

[2026-12-10T15:56:34.669180+02:00] RC47 ACTIVE_VERIFIED ? update 5a833febf94946d58b98697291363eb0; source a7d52ac450a714c52c284875c355c17e8e6cc2c4; production-target candidate a5ee27820e3a4918992755c32871a264 revision 2. 12/12 tests passed in 12.83 seconds, source_changed empty; evidence test-1f0c8e611738470bab541da39c711e80.json. Six exact source/test files match installed candidate hashes and published source. Activation requested once, MCP disconnected with INVALID_ARGUMENT during transition, durable journal STARTING then ACTIVE_VERIFIED. Actual safe_mode_status and authenticated mcp_identity_probe confirmed RC47 and Production active. Full system health listed all services operational, no active tasks. Returned chat to normal and restored feature-worktree binding. Current connector tool catalog still cached: mcp_conversation_locator_test not yet exposed in this chat; user refresh required. Current-session native/catalog evidence previously passed in feature source, but the newly registered tool has not yet been invoked through live refreshed connector. Independent fresh-chat acceptance pending. Derived URL is not a directly observed canonical URL; no binding or authority granted. No dependency, permission or desktop-app changes. No Codex CLI or browser required for the diagnostic test; native ChatGPT app and synced local catalog are prerequisites.

### Stage 19 dependency-aware deployment
- Candidate tests build a separate pinned environment when the lock changes. No live interpreter mutation.
- An unapproved owner handover is rejected before setting the admission fence or recording a launch.

### 0.33.0rc2
- Fix Add Server: save unverified SSH drafts without allowing connection, then approve the first fingerprint without reentering credentials.

### 0.33.0rc3
- Fix SSH Manager action flow, host-key probe responsiveness, and explicit authentication/connection results.

### 0.33.0rc4
- Simplify SSH first-use host-key approval, keep strict pin checks, and refresh server records before local edit requests.

### 0.33.0rc5
- Expand chat-directed SSH server management and credential presence indicators; keep credentials local and require owner approval for enrollment changes.
