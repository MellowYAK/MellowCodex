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

Stage 15 introduces the central OwnerBroker-backed authority adapter and connects Development and Simple Supervisor Automation to reusable policy decisions. Identity remains an independent exact-target check. Owner control-plane and protected installation are still owner-only.

Current stage checkpoint: `15/VERSIONINFO.md`.

## 0.32.0rc42 - Stage 14 connection-only repair (2026-12-09)

RC42 Stage 14 connection-only repair. Reuse the existing worker URL candidate when no canonical locator is present; preserve the authenticated local owner confirmation gate. Existing supervisor details now has a connect-only confirmation button, independent of automation grants, with revision and target checks. MCP returns structured owner_confirmation_required or blocked errors instead of generic tool failure. Desktop, inventory, observation and binding failures have distinct states. Six focused tests passed; RC42 deployed ACTIVE_VERIFIED through Guard update 94cdd38e8d004d50a2a21a9203526ecb; source c4895aeb161c74b40fb5914c258237f505db1554; 23/23 mandatory tests passed in 30.88s; Hub healthy. Live readback of existing customer test supervisor preserved its received candidate, revision 3 and disabled automatic grants. Actual MCP worker-connect call now returns structured owner_confirmation_required HTTP 409 with exact local confirmation requirement and connect-only action; no tab opened or message sent. Owner-confirmed exact target reuse and binding passed isolated fixture only. Next owner selects existing Simple Supervisor details and presses Confirm exact worker URL and connect, verifies URL, then read back browser binding. Do not impersonate owner or change send grants. Stage 14 remains IN_PROGRESS. RC41 external URL receipt was customer-tested; RC42 live connection still requires owner confirmation. No send or continuation changes.

## 0.32.0rc41 - Stage 14 locator reception (2026-12-09)

RC41 Stage 14 locator receipt only: Simple provision accepts the actual worker URL in existing expected_url argument even if not yet linked; persists it in existing supervision record and exposes worker_received_url, worker_url_received, source and verified distinction. Existing saved locator reused automatically. Unverified candidate remains subject to existing owner verification; conflicting or foreign linked URLs rejected. No navigation, send, continuation or grant changes. Five focused tests and compile passed. RC41 deployed ACTIVE_VERIFIED via Guard update 6654fd0f36f84f6ea8a387caa1b17378; source 53ad6be56c916e99794b992bd60075d60782ac5d; mandatory 22/22 tests passed. Live MCP provision of the existing paused developer Simple supervisor returned worker_url_received=true, exact existing saved locator and verified=true; readback confirmed same supervisor, revision 6, lifecycle paused, no automatic status, continuation or send. No browser operations performed. The unlinked-URL reception path passed isolated gateway-to-server regression, not a new live external-chat test. Next user acceptance: external chat passes its own actual available URL via expected_url, then verify worker_received_url only. Automatic identity discovery where provider does not expose it remains unresolved. No further Stage14 functionality requested in this narrowed repair.

## 0.32.0rc40 - Stage 14 activation repair (2026-12-09)

RC40 Stage 14: one protected owner activation action for an exact saved URL, owner-confirmed reported candidate, or owner-selected existing embedded tab (no manual URL paste). Native target inventory is independent of renderer attachment; selected target is revalidated before binding; no automatic grant until exact browser binding succeeds. Bounded status and continuation use existing owner-session gate. Four focused tests and compile passed. RC40 deployed ACTIVE_VERIFIED via Guard update d1fd797d649241f1917275dd6ec61698; candidate 573881792ca1423fa164a36dc78a6a5f rev91; mandatory 21/21 passed in 29.45s. Installed version 0.32.0rc40; Hub and Guard health verified. Source 3214e5e7e87b327ca23cad2ce95b2c1cdf213f6f. Original acceptance supervisor preserved; URL remains null, automatic status and continuation false, remote_sent false. Owned desktop IPC operational in background; direct native CDP list probe returned 8 targets in 0.12s and verified 4 embedded tabs, but subsequent Hub supervisor connection snapshot still reported browser_unavailable. Do not claim a live binding or send. Next: existing worker supplies actual identity if client exposes it; otherwise owner selects exact already-open embedded target in existing Simple Supervisor details (no copied URL) and confirms bounded activation. Missing upstream identity and required owner confirmation are genuine blockers; do not infer target or bypass consent. If Hub inventory fails during activation, inspect its exact transport error. Stage 14 remains IN_PROGRESS. External client identity remains unavailable for the original test, and no live send or continuation has been verified.

## 0.32.0rc39 - Stage 14 identity repair (2026-12-09)

Stage 14 identity recovery: existing MCP assistant replies can be submitted using local_chat_id and the exact saved user parent without a new conversation_key. Self-reported identity remains an unverified candidate until independently confirmed. Simple provision can open the saved exact worker on explicit request, and registers a non-executing anchor when no matching task exists. Correct owner feedback projection, preserve unassociated report evidence, and display candidate/missing identity in EN/HE/RU. Focused build and 3 Stage 14 tests passed. RC39 ACTIVE_VERIFIED via Guard update e8642a91589343d4b79abf56be3af540; candidate 58bc454d1bb342dca156ae8fe9df065f rev90; 20/20 mandatory tests passed in 40.75s. Installed version 0.32.0rc39; Guard healthy, supervisor_healthy and observed_healthy true. Source dbfe86319b8c586dd2c72f47a11318d3193fbf80. Live MCP session on original acceptance supervisor returned identity_report_required with existing-chat report coordinates; external URL still null, status requests/continuation disabled. No duplicate chat or permission change. Missing actual client identity remains unresolved; no end-to-end live acceptance. Next: existing worker submits its actual available identity via refreshed sync schema; if unavailable, an authorized client identity source is required. Owner approval for candidate and automatic send remains separate. Live automatic delivery remains unverified; missing provider identity cannot be manufactured by the server. Existing owner consent remains required.

## 0.32.0rc38 - Stage 14 repair (2026-12-09)

Active verified runtime RC38. Stage 14 repair: the existing owner UI connects the exact MCP worker through the internal background browser and enables bounded status/continuation; first status-only reply may trigger one correlated continuation, subsequent continuation requires progress; unique matching task anchor reuse; read-only session exposes next action and delivery receipt. Existing owner gates and exact target checks retained. Focused Stage14 regression: 2 passed; compileall passed. Live browser acceptance pending. RC38 deployed ACTIVE_VERIFIED via Guard update b4f25aa1dd0449fda6d098a28fffedce; candidate 5f247e69dcec481bbaca0bca0e340978 rev89; mandatory 19/19 passed in 27.76s; installed hub version 0.32.0rc38, Guard healthy/supervisor_healthy/observed_healthy true. Source commit 98c2af2e20059312042fad4f82a6c6cac5dc2f2b. Live browser delivery/continuation/stop and visual UI not verified. Existing owner UI approval remains required. A unique existing matching anchor can be reused; no-task chats still require an existing task. No provider adapters added.

# MellowCodex release / stage index

Stage numbers are independent of release versions. Read the numbered VERSIONINFO.md before continuing.

## Current
- Stage 14: [checkpoint](14/VERSIONINFO.md), DEVELOPMENT_COMPLETE; active 0.32.0rc37.

## Historical Git evidence (not proof of live acceptance)
- 786fbb4 Record RC36 deployment and Simple Supervisor continuation
- 33fb1f6 Add Simple Supervisor stage 12 (0.32.0rc36)
- 0e285f2 docs: record RC35 deployment and actual installed UI observation
- e5fbaee RC35: integrate confirmed MCP return with existing advisory receipt
- b6d6b41 docs: record verified RC34 activation and remaining Stage 11 limits
- 09096b9 RC34: integrate existing MCP delivery receipts into localized supervisor workspace
- a9df421 docs: record RC33 deployment, six Stage 11 gaps and final goal
- 6e74802 RC33: persist Stage 11 reviewer intent and scoped delivery receipt provenance
- 495fed8 docs: record deployed RC32 MCP-only recipient exchange
- 4ced433 Stage 10 RC32: owner-approved recipient-bound MCP-only advisory exchange
- 8bdd967 docs: record RC31 Stage 10 deployed identity exchange and remaining live acceptance
- ac8832b Stage 10 RC31: preserve existing review previews during reciprocal identity exchange
- 4114c08 docs: record Stage 9 RC30 browser lifecycle deployment
- 916a1fc Stage 9: embedded browser lifecycle and independent conversation observation (RC30)
- 30be994 docs: standardize release history and record RC29 active deployment
- 180251f docs: record successful RC29 Stage 8 deployment after restart
- f3ed72c docs: record Stage 8 RC29 source and Guard recovery blocker
- 711ac87 Stage 8: reconcile model and browser conversation identity (RC29)
- 81fe814 docs: record Stage 8 RC28 deployment and successful persisted association
- ffc4dc9 Stage 8: preserve durable reviewer association and exact reconnect (RC28)
- 3048757 Stage 8: persist final conversation identity and recover exact delivered reviewer (RC27)
- 736cd81 docs: record Stage 8 RC26 deployment and unresolved live linking
- 3a3728e Fix Stage 7 reviewer binding after delivered bootstrap (RC26)
- e88c126 docs: record completed Stage 7 RC25 deployment
- bc5fa36 Stage 7: automatic, saved and manual reviewer selection (RC25)
- bc80ace Record RC24 deployment and live acceptance blocker
- 513f73a Supervisor RC24: require first exact remote worker report
- 58ff332 Record verified RC23 stage 5 deployment
- 48efbce Supervisor RC23: integrate activity and evidence in existing workspace
- a9913d5 Record verified RC22 stage 4 deployment
- 31ff978 Supervisor RC22: task lifecycle and verified completion boundary
- cb69dba Record verified RC21 stage 3 deployment
- a1d7af3 Supervisor RC21: schedule approved exact reviewer evidence delivery
- ec88673 Record verified RC20 stage 2 deployment
- a81ef21 Supervisor RC20: bounded automatic status-only requests
- 80c76bd Record verified RC19 reporting deployment
- d788488 Supervisor RC19: integrate linked worker report intake
- 624900a Record verified RC18 Guard deployment
- a515d98 Supervisor RC18: observe linked chat activity independently
- 4abfb3b Record RC17 Guard verified deployment
- 51a45ec Integrate Supervisor V2 reporting and final review RC17
- 6bc3642 Accept Stage 6 with real local review during active execution
- fef5f2e Record live Stage 6 acceptance and review route repair
- 2cf7fa6 Record Stage 6 active review deployment evidence
- 1100506 Record Stage 6 session interface activation
- 235eb7f Record Guard product scope and Stage 5 activation
- 5f99609 Keep Stage 5 evidence monitoring independent of active work
- b41cf3c Document Stage 4.6 live MCP advisory acceptance and handoff
- 55544b9 Record Stage 4.5 Guard deployment verification
- 934a648 Complete scoped Stage 4.4 MCP status activation
- e628ca1 Document stage 4.3 second-session consent verification
- 9e61c05 Record Stage 4.3 deployment and desktop launch
- 5ccd55c Record mandatory candidate gate for Stage 4.3 activation
- b94ae54 Record active Guard and deferred Stage 4.3 install
- 23b856c Record Stage 4.3 code handoff and inactive runtime
- bf7346d Document Stage 4.3 protected dispatch blocker
- d6732cd Record restored MCP lifecycle and Stage 4.3 boundary
- 3fa85b4 Prepare Supervisor V2 owner trust boundary and OAuth identity validation

See CHANGELOG.md, VALIDATION.md and SIMPESUPERVIZR.MD for recorded release capabilities and actual deployment evidence. Historical gaps remain unknown.

## RC37 candidate
- Stage 14: source prepared; build, Guard activation and publication pending. Historical stage folders created only where Git messages explicitly identify a stage.

## RC37 ? Stage 14 checkpoint
- Source published; compileall and 18 mandatory Guard tests passed. Full approved candidate prepared, activation blocked by independent health. RC36 active. Live acceptance pending. See [Stage 14](14/VERSIONINFO.md).
- Historical stage 1 and 13: no explicit matching stage commit found in bounded feature-branch history; do not infer completion.

## RC37 ? deployed
- Stage 14: ACTIVE_VERIFIED; 18/18 mandatory tests passed; runtime RC37 verified by Guard and MCP. Customer acceptance pending. See [Stage 14](14/VERSIONINFO.md).
