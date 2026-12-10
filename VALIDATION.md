## 0.32.0rc47 - Stage 18 locator diagnostic (2026-12-10)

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

Pending final evidence at source integration: central authority adapter added; Simple Supervisor and SelfDevelop integrations added; version aligned. Required evidence before release: compileall, focused central authorization/Simple Supervisor/SelfDevelop tests, Guard release gate, installed version readback, Hub and OwnerBroker health, and live existing-supervisor connection attempt.

No customer acceptance is claimed until the live Stage 14 worker is observed and bound.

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

## RC37 Stage 14 development checkpoint

Source integration prepared. Prior timed-out run wrote source and test but had no final test result. Compileall passed; focused Stage14 test 1 passed (17 deselected); Guard gate pending. Live acceptance not yet verified.

## 2026-12-07 - Guard test compatibility preparation

- Independent test environment E:\AI\tools\guard-test-venv-stage43, provisioned from existing requirements.lock.txt; 127 packages, pytest 9.2.0. Actual original remote and scoped Stage 4 regressions: 33 passed, task 0ae1aab92daf4421a47da33ea99114c5. Actual synthetic subprocess fixture: 5 passed, task 174afbb5bb394747943cd8945b44e5c4. Existing acceptance tests unchanged.
- Guard installed baseline 0.1.1-9d12bd446a922fd3: all 24 source members matched tracked baseline after line-ending normalization, installed manifest hashes verified, task 3c07559803724dcc8a74dc5e920b0938. Candidate 97ceeb9455f948d7aae4922a1397e7e4 rev22 and failed receipt retained.
- New independent environment is a development test artifact, not an approved protected interpreter. The existing installer and start scripts require the owner-selected pinned trusted interpreter; no change to this check. Actual protected release preparation/activation requires the supported owner workflow, review of the source and trusted interpreter, and preservation of existing configuration. No live Guard or Hub changes.

## 2026-12-06 - Stage 4.3 protected upgrade preparation

- Task 7aad0704e28c4f6ca75a6f075c49cf01 rev9: corrected PowerShell HOME automatic variable collision; parser and real installed-baseline dry run passed, wrong package and baseline rejected, fresh install still rejects existing service. No service change.
- Task 7f5a7cc9bfc943bdb1f59c039d976d4b rev9: corrected null File.Replace backup path marshaling, isolated replacement/restoration passed, 13 focused Python tests passed in 2.02s, including exact transition client pins. No live restart, rollback or owner authorization tested.
- Existing package from 2d18343a974903a27a46dbd89d437afa962f76c5 retained; SHA256 8293630bfc5d83a78a78349b1364d324766821f351e5958d8c98176af2a14ab8. Guard external connector responds but independent supervisor health remains unverified; no activation.

## 2026-12-06 - Stage 4.3 protected consent matching

- Task 4383804005ef4beb8e75348b8cb6d4f9: 11 native assertions and 10 isolated Python tests passed (1.83s), exit 0. Tests cover mismatch, absent and expired grant, revocation, reload, no mutation, malformed receipt and revoked OAuth during query. Synthetic records and mocked IPC only; compiled native fixture removed.
- Actual protected service IPC, independent connector authority, owner approval, restart and live delivery NOT_RUN. Existing reviewed client hash, owner control authorization and delivery paths unchanged.

## 2026-12-06 - Stage 4.3 connector pairing source milestone

- Focused pytest tests/test_stage4_connector_pairing.py tests/test_stage4_oauth_identity.py: 14 passed in 4.55s, exit 0, task bcd4980c12084e5488ba8e67731c6d48. Five new tests cover refresh, grant isolation, revocation, substituted identity and read-only gateway result. No real OAuth tokens or owner consent used.
- Stage 4.3 remains open: fingerprint is not a credential or independent owner proof. Protected broker client hash pin and trust boundary still require a supported verified integration before any delivery. No live service, grants or delivery changed.

## 2026-12-06 - Stage 4.2 owner consent workflow source

- Native synthetic fixture tests/FeedbackOwnerRequestTests.cs: 17/17 assertions passed, exit 0, task 2057e77f5d7d4d85aed999d82a5e8cbc. Final OwnerControl compilation passed. Generated fixture and executable removed.
- RDP enabled flag and running TermService observed in task a33c42708442475e9edd009fc50d8333. External connectivity, independent owner session and interactive UI acceptance NOT_RUN. No remote access settings changed.
- No actual grants, protected installation, live dispatch, or service changes. Stage 4 remains open.

## 2026-12-06 - Stage 4.1 native consent record

- Native C# synthetic fixture tests/FeedbackGrantPolicyTests.cs: 21/21 assertions passed, exit 0. Includes default deny, exact target, invalid scope/expiry/fingerprint, independent policy revision, serialization/reload, stale revision, revocation, corrupt record rejection and executor denial. Task b89042f7431945bb8ea478963011c5a7.
- Earlier same-step source compiled MellowOwnerService, MellowOwnerClient and MellowOwnerControl (task d2799b5a6a7e4d188a2b14b4b44544e4); final source compiled in native fixture. Temporary executable outputs removed. No installed service or policy state accessed or changed.
- Actual owner control pipe, persistence across real service restart, remote enrollment, authenticated delivery and protected installation NOT_RUN.

## 2026-12-06 - Stage 4 connector identity prerequisite

- Native broker source: seven files verified identical to main 48f8b49600a70f0acfc161c23a83ef511dcd9972. No new native build or service installation.
- Isolated pytest tests/test_stage4_oauth_identity.py: 9 passed in 1.27s, exit 0. Synthetic tokens only. Valid grant, substituted context, revocation, wrong grant client, resource/scope mismatch and expiry tested.
- No live connector or independent owner authentication tested. No owner permissions granted, no browser submission, no service changes. Stage 4 remains open.

## 2026-12-06 - Supervisor V2 review context (development)

Focused Python assertions exercised the actual review-context constructor with an isolated plan fixture: plan criterion pending state and objective identity, evidence basis and schema version, known secret redaction, default exclusion of reply excerpt and raw top-level tool output, stale basis and modified snapshot rejection. Exit 0; exact output: review_context: provenance, redaction, stale_rejection. This is a focused fixture, not a guarantee of comprehensive redaction or live external review acceptance. No information was sent externally.

## 2026-12-06 - Supervisor V2 provider contract (development)

Focused Python assertion check using the existing hub Python environment and actual feature worktree: local adapter with a tool-free engine fixture preserved the review schema and returned model metadata; deterministic advisory provider required no inference; unconfigured local and unsupported provider selections raised ValueError. Exit 0, output: provider_contract: local, advisory; invalid_selection: rejected. This is a contract fixture, not real external-provider or deployed V2 acceptance. The existing installed V1 supervisor independently observed the recorded approved criterion and recognized the first development milestone. No dependencies or deployment changes.

## 2026-12-05 - 0.31.0 source release

The 0.30.0 feedback and infrastructure evidence below is historical and is not a new test run. A current authenticated MellowCodex health call completed successfully: Hub, MCP gateway, Guard API, Guard gateway and OwnerBroker reported operational; both external connector round trips were reported verified by the shared health backend. Overall local status remained unverified because the installed relay status returned JSONDecodeError. Guard supervisor ownership is distinct from observed service health (supervisor_healthy=false, observed_healthy=true). No service restart, live dependency swap or rollback test was performed for the metadata release. Only synchronized metadata and documentation are changed.

## 2026-12-05 — Guard owner handover

Current continuation: PowerShell parser accepted `switch-hub-python.ps1`, `start.ps1`, `stop.ps1`, and `handover.ps1` with zero errors; focused control-plane tests passed 12/12 (2.20s). Guard installer DryRun passed and owner handover DryRun passed. The first live handover stopped before selection because the old relay CLI ran from a wrong working directory; the active pointer remained unchanged. A direct, owner-run relay status and stop from the installed release directory returned structured JSON and exact signed ownership. After the working-directory fix, Guard release `0.1.1-b8c6e2bf5a9716f5` reached `ACTIVE_VERIFIED`, but its UAC process inherited elevated ownership. The verified official stop followed by ordinary-user start restored `service_health --preflight Start all false` to `accepted=true`. A later deferred handover to `0.1.1-9d12bd446a922fd3` passed DryRun, owner stop/select, ordinary-user start, owner finalize, and ordinary-user ownership preflight. Hub control-plane update `ccd08b8283be4a45914f4bba3483b82b` reached `ACTIVE_VERIFIED`; live source SHA256 matched the worktree. MellowCodex MCP challenge/ack returned `verified=true`. Local authenticated Guard status returned `state=verified`, `observed_healthy=true`, `supervisor_healthy=false`. External Guard connector and a real dependency environment swap were not tested. These checks do not certify the deferred rollback path.

Control-plane content classification: `tests/test_control_plane_update.py` passed 11/11 (2.67s), followed by the exact version-manifest assertion 1/1 (0.25s) after the test changed. Neither check verifies a dependency environment swap.

Dependency preparation branch: focused control-plane tests passed 12/12 (1.42s); after moving the missing-lock preflight before journal creation, 12/12 passed again (1.29s). The new preparation test uses an isolated fake interpreter and checks that activation refuses before stopping services without owner handover. A real environment build or switch was not run.

Owner interpreter selection branch: focused control-plane tests passed 12/12 (1.39s) using a fake service driver and interpreter; this verifies the owner gate and interpreter argument only. The local shell did not expose `python` on PATH, so the repository's existing `.venv\Scripts\python.exe` ran the test. No Guard configuration change or live swap was performed.

The 23 release source files copied to `guard_runtime/` matched the installed release manifest SHA256 values. PowerShell parser checks for install, handover and stop returned zero errors. Installer DryRun and elevated handover DryRun passed; the latter identified two stale receipts. The owner-installed release is `0.1.1-b7d9e86eed069841`. Exact Guard and gateway receipts and running PIDs matched that release, the signed relay reported `running` and `owned=true`, local ports 8898/8896 accepted TCP, and the unauthenticated local `/guard/mcp` request returned 401. The interrupted handover journal was recovered to `ACTIVE_VERIFIED` after owner checks. No authenticated external MCP call or dependency environment swap was verified.

Subsequent start/stop source changes passed PowerShell parsing. Release `0.1.1-add6d2adcb8b0225` was prepared and its owner handover DryRun passed, but activation refused an uncertain relay stop and did not switch the active release. No additional installation attempt was made after this result.

## 2026-12-05 — 0.30.0 activation and deployment gate

Candidate 9c082a1d603b4f9cadc5daf56059e9c4 revision 1 retained verified evidence: 210 passed in 44.79s. The new control-plane gate tests passed 10/10 in 1.37s. A separate isolated updater self-replacement and rollback test passed 1/1 in 0.43s. The patch-worker version-only gate test passed 1/1 in 0.27s; this later change is source-only until independently activated. Version-only pyproject updates are accepted while dependency changes remain blocked. Control-plane update 09a5b5b76a5742bb95c2a88117dcad56 reached ACTIVE_VERIFIED; local Hub and MCP Gateway returned HTTP 200. External ChatGPT feedback was not exercised.

## 2026-12-05 ? 0.30.0 source delivery, no new validation

Historical evidence: candidate da0041f4dbb54aee9f5b43883a6b558f revision 18, 195 focused tests passed in 38.31 seconds. The isolated live runner demonstrated recorded local effects, pause, final evidence and durable state readback. It did not establish an authorized external continuation receipt.

Later revisions add structured drafting, local semantic review and its optional monitored integration, GUI/MCP settings and source documentation. The user explicitly deferred further tests to client acceptance. No fresh test result, production verification, deployed release or successful external-feedback receipt is claimed for the source delivery. The existing Guard release requirements remain in force.

## 2026-12-04 — 0.29.1 registered Handoff backend route

`tests/test_api.py::test_mcp_handoff_accepts_registered_external_backend`: 1 passed in 3.08s. The test uses a registered in-process external adapter fixture, invokes the MCP gateway functions through the Hub API, and checks that the destination owns the task and file claim. This is isolated fixture evidence, not proof that a production external adapter is installed or that a live external project completed a handoff.

## 2026-12-02 — 0.28.0 source and integration verification

Version metadata is 0.28.0 in both pyproject.toml and hub.__version__; the installed Hub package interpreter also returned 0.28.0. Full suite: 1,362 passed in 285.08 seconds with pytest -q --tb=short; no failures. Executed using the repository-local Windows venv, which was provisioned with the declared optional Qt test dependencies.

Fresh system health evidence: MellowCodex and MellowGuard external connectors each reported operational, OAuth accepted_at_last_call, and external round trip verified. DNS/network diagnostics completed; forwarded HTTP returned 200. The combined local result is unverified because the Guard authenticated supervisor probe returned ExceptionGroup (MCPError) and SSH authentication evidence is stale. The report still classified Guard and its gateway operational; the model was intentionally unloaded. No service restart or deployment was performed for this Git publication.


## 2026-11-26 — service lifecycle candidate

43 focused tests passed in 3.48s in the isolated Windows source copy E:\AI\artifacts\codex-lifecycle-repair-20261126. PowerShell parser passed. Prior shutdown record 39aa03a50e466f3ef8d23a269dd1d720 verified owned services stopped, desktop closed, then Windows rejected non-forced power request with exit 1271. This change does not alter Windows power policy or claim physical shutdown fixed. Live pair restart pending.

## 2026-11-14 - 0.27.0 source snapshot

The current source includes a new owner-gated Skill Shops one-call fast path; candidate test suites `tests/test_skill_fast_paths.py` (3), `tests/test_skill_shops_lifecycle.py` (3) and `tests/test_skill_shops.py` (4) passed. Running installed `system_resource_snapshot` 4 times via authenticated HTTP returned 200/exit 0 and wall times 2029.63, 341.24, 332.63 and 335.40 ms. Three isolated temporary fast installs returned test-pass and 110.66, 105.65 and 106.14 ms. No power actions were run during benchmarks. See the dated release notes for limitations and Guard supervision caveat.

## Unified system health status - 2026-11-13
Status retry and independent public health route hardening (2026-11-13): Candidate ef546af303bf4482bd285f6fa3473f17 rev4: 18 passed; update b414018659554b03b489566e534e5ca7 ACTIVE_VERIFIED. Post-activation exact source hashes matched, live authenticated Hub /api/service-health?compact=true returned HTTP 200, schema v2, core services operational; Guard supervisor evidence can independently remain unknown. Concurrent source change blocked the next prepare safely. After preserving live modifications, candidate 1b43c53b30964170b26c8da8f83c6bba rev2 passed 27 focused tests, including separate public HTTP 503/MCP cases; update 652918ce421e44fb839d9a6e20b3c0df ACTIVE_VERIFIED. Live local new-chat '?????', 'Status', '??????' each returned done via shared_service_health_snapshot, model_inference=false. Actual external ChatGPT brand-new chat tool auto-selection, UI button clicks, generic Guard.status() fix, physical reboot and arbitrary network outage recovery were not verified.


Guard release IDs: 11b6ee2c58cb4cde92a3da3efdd42e7e and 5a29e19cd93b46f1adbb99847bafc361 both ACTIVE_VERIFIED. First candidate revision6 passed 11 focused tests. Follow-up candidate revision2 passed 12 tests. Live installed Hub and direct fresh-chat submission passed; a Hebrew "סטטוס" and English "status" each returned a completed read-only status task without local inference. MCP connector proofs for MellowCodex and Guard were fresh and successful. Live Hub/Guard/gateway statuses were backed by authenticated external MCP paths; local independent probes can remain inconclusive without a false outage. Intentionally disabled inference was classified as intentional stop.

Limitations: one separate public relay health HTTP probe returned 503 while actual authenticated MCP worked. Generic Mellow Guard status() provider error and ChatGPT MCP tool inventory caching are independent and not claimed fixed. ChatGPT client automatic multilingual tool invocation and UI visual clicks were not verified. No restart, network change, permission change or data deletion. Git changes coexist with preexisting dirty concurrent project work.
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

## 0.24.0 installed browser validation - 2026-11-11

Main tracked implementation task: bd9960596a9a4cf5b2b281da7331ef21.
Latest runtime update: e80ff041a85246eba94738e37458860d, ACTIVE_VERIFIED. Final candidate 38d9c1d467a64ddb8b449397a759f13a revision 1 passed 14 focused tests (Unicode/restart, renderer recovery and entity contract). Earlier overlapping focused checkpoints passed 84 tests, 13 updated input-contract tests separately, and 22 entity/disclosure tests; these counts must not be added as unique coverage. Earlier broad-core failures remain historical failures, not passed acceptance.

### Agent-owned live evidence

| Case | Task | Result |
| --- | --- | --- |
| Complete independent disposable setup | acf4ea36b0634809bc9ac5d652703e45 | Profile, terms, Continue, workspace, Finish and fresh entity-bound assessment passed without GPT guidance. New receipt de780e6b-43f1-4bf6-8e11-c7ea4089962c. |
| Assisted final-stage recovery | 141c0463c99b4134a7b52f49a058b551 | New receipt 522e1354-572e-4f49-b374-86657aeffc10; GPT correction plus narrowed verification tools required. Not independent success. |
| Hebrew public page | a58488cb805f4eb3b6461ab3193f7cce | gov.il title, heading and two controls grounded in DOM; no site mutations. |
| English public page | 771e2f465a1f4f50bff1a166020d48cf | BBC title/control recognition passed; heading case NEWS versus DOM News is a minor discrepancy. |
| Russian public page after correction | d8eecf8155c0486db0d6f6c781ca1800 | Wiktionary exact title, heading and labels passed without feedback; control purpose explicitly inferred. Incoherent screenshot omitted; DOM reading only. |
| Combined multi-site task | 70fbffa355a64386a1df32a2828a76aa | Failed to advance from first site; cancelled, not accepted. |
| RBC native hang | bbc074a2b1d142959d9a1dd6001d9c14 | CDP and native IPC timed out; Windows confirmed hung GUI. Root cause unresolved. |
| Equivalent URL/restart baseline | e9081b7f48d6487a9775488c52856dbb | False Unicode URL rejection and stale target caused failure; fixed and retested by Russian case above. |

### Actual full-task model measurements

All samples use the existing qwen3.5:4b runtime and include retries/feedback model calls within each task. No extra summarizer or embedding service was added.

| Workload | Model calls | Input tokens | Output tokens | Prompt seconds | Generation seconds | Model total seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Earlier setup with incomplete verification | 20 | 186009 | 1316 | 374.155 | 200.074 | 576.439 |
| Same-goal pre-entity-fix setup, failed verification | 18 | 140035 | 1773 | 281.561 | 254.487 | 538.924 |
| Independent accepted setup | 12 | 86662 | 774 | 173.732 | 101.856 | 277.218 |
| Assisted final-stage task | 14 | 108027 | 1718 | 215.894 | 241.580 | 458.847 |
| Hebrew reading | 2 | 14777 | 212 | 28.782 | 30.027 | 59.162 |
| English reading | 4 | 26527 | 162 | 52.495 | 19.569 | 73.054 |
| Russian failed URL/restart baseline | 6 | 51541 | 1061 | 100.077 | 160.441 | 261.745 |
| Russian reading after correction | 4 | 32500 | 298 | 62.287 | 43.036 | 106.207 |

Independent setup elapsed 324.699 seconds from creation to waiting-review; model time 277.218 seconds excludes tools/orchestration. A single before/after pair yields 38.1% fewer input tokens and 48.6% less model time against the failed 18-call setup. Small non-random samples with changing failure outcomes do not establish general percentiles or universal speedup. All 14 selected development/live tasks, including failed attempts, consumed 1,004,244 input tokens and 3,408.686 model seconds; optimization development itself was not free. Cache/resource/model-reload statistics were not systematically measured.

Read-only archived chooser replay preserved requested controls previously missing under 2500-character compaction. Earlier packet estimate 26,619 to 23,064(-13.4%) is estimated, separate from actual whole-task counts. Default browser disclosure now 13 core tools with smaller verification focus; explicit groups remain discoverable.

### Installed checks and preservation

Installed UI guidance-dialog readback and source-hash evidence are in the local validation artifacts. Live tasks exercised the installed MCP-to-local-runner path. No history, project, skill, permission or browser profile deletion. Before/after preserved counts: 104 chats and 10 projects; task count grew with recorded tests. Desktop recovery stopped only the verified hung GUI and its Qt children after graceful IPC failed, retained the profile and archived session metadata, and removed only the disposable RBC URL from automatic restore. This is an operator recovery, not a certified automatic restart feature.

Local artifacts: E:/AI/artifacts/browser-agent-implementation-20261111/FINAL-BROWSER-VALIDATION.json; hung-desktop-recovery/operation.json; INSTALLED-READBACK.json; installed-guidance-panel.png; exact candidate receipts under E:/AI/candidates. Private artifacts are not committed.

Remaining: original real OAuth renewal, broad multi-site reliability, full native-hang root cause, full rollback activation drill and physical shutdown/reboot/logon acceptance are unverified. Existing successful controls do not establish those outcomes. See docs/BROWSER-AUTONOMY.md for rollback and safe power operation.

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

## Context memory 0.20.0 candidate validation (2026-11-10)
Actual isolated ordinary workflow: one read_file, exact expected code, two model calls, 10,286 input / 48 output tokens; no file mutation. Shared HTTP settings set/readback legacy/shadow/bounded passed.
One paired historical final packet, no tools executed: actual input 19,621 -> 8,205 (58.2% reduction); wall 11.297 -> 16.343 seconds. Cache/order and differing output lengths confound latency. This is NOT whole-task savings or proof of faster completion.
Focused tests cover protected corrections, current image, complete exchanges, overflow, incremental recovery, pending identities, cancellation/CAS, source hash/pagination, explicit project sharing and scope exclusion.
No p50/p95 claim, no semantic index, no exact tokenizer claim. Deployment and UI/MCP live evidence must be read from release artifacts; candidate success alone is not deployment proof.
Artifacts: E:/AI/artifacts/context-engineering-validation-20261110.

## Service health panel 0.19.0 - 2026-11-10

Deployment: version 0.19.0 is active in Hub/MCP and the native desktop. The existing independent update supervisor reached ACTIVE_VERIFIED, most recently update 2e92e6cb5bb84010aa0c8651161065e5. Desktop reloads used graceful IPC and retained the existing profile/session. The existing recovery mutex coordinated each deployment; the scheduled task was not disabled.

Actual native UI: top indicator and Tools > Health and Services opened the same panel. Right-click tray exposed the requested service actions; Check was clicked. Service action buttons disabled while a durable action was active. Technical detail is expandable and Guard warning remains visible.

Actual MCP stop/recovery: Stop receipt fcbd79e44437a33423cf4bf27fa0da1b completed. MCP stayed stopped for 70 seconds while the real scheduled recovery task ran (LastTaskResult 0); Hub and Ollama PIDs remained unchanged. After fixes, actual panel Start receipt 9b8965784d42f6e31c4754f96dfb2fe2 and Restart receipt 91188c276f34b0d2cf809c4af4ac5f8e completed on their first postcondition observation. One launcher/interpreter pair per managed Python service and one Ollama process remained; no duplicate copies or active user tasks were present.

Actual offline rescue: with no active tasks, Hub-only Stop receipt 23e5944df7aaf7ebaed8d19f343f373b completed. Port 8876 was closed, and the native panel was closed and reopened visibly without Hub. Start receipt 5519dad90f5ae43c67991b1c5ca04261 restored Hub; Ollama PID stayed unchanged. hub-offline-acceptance.json ended completed with an empty final active-task list.

Actual remote evidence: a nonce delivered to ChatGPT through MCP was acknowledged in a separate MCP call after recovery; verified=true. This proof expires after 120 seconds and is never inferred from an open local port. New named service tools are registered server-side; this existing ChatGPT session did not rediscover them. Shared endpoints were exercised through the existing authenticated MCP exact-command runner, not claimed as new-tool invocation.

Diagnosed during acceptance: controller output pipes could be inherited by long-lived children and prevent completion; file-backed output fixed this. Windows TCP enumeration sometimes lacked an accepting PID for an idle probe; a bounded partial HTTP header materializes the exact reverse loopback tuple, retaining executable/cwd ownership requirements. Explicit actions now wait at most 30 seconds for scheduled recovery's existing mutex. Hub stop recognizes both existing reconciler and supervisor launch forms. Failed/interrupted receipts remain failed/interrupted; no failed result was relabelled successful.

Guard: authenticated status returned healthy=false with started_pids empty. Its supervisor requires the pair it started, so this warning is distinct from reachable Guard MCP. It is not hidden or repaired by changing owner permissions. Model unloaded is shown idle, not an Ollama failure. Network settings were not changed; no claim of fixing DNS or changing IP addresses.

Tests: the 12-test focused health/controller/integration/retry/shutdown set passed (1.64 seconds); the final Hub stop invocation change passed the eight relevant health/shutdown tests (1.37 seconds). These are fixture/code checks, distinct from the native and service experiments above. Ten candidate probes also returned the actual Guard accepting PID. Catalog readback retained 23 installed packages and 100 mapped capability IDs; this is not proof all capabilities work end-to-end.

Local private evidence stays under E:/AI/artifacts/service-health-panel-20261110, including controlled-stop-start.json, final-runtime-acceptance.json (contains successful MCP stages and the earlier Hub-only failure), hub-offline-acceptance.json (the corrected Hub result), and panel screenshots. Runtime data, logs and screenshots are not published in Git.

Limits: no physical reboot, locked-session test, real network outage, OAuth re-consent, elevated broker mutation or destructive whole-agent shutdown was performed. Whole-agent confirmation/task guards were tested as fixtures; actual acceptance used only idle Hub and MCP transitions. User tasks were preserved, not used as destructive shutdown fixtures. This change does not claim to fix previously reported rendering artifacts.

## 2026-11-10 browser interaction repair (0.18.1)

26 focused regressions passed; three Node fixtures skipped. Actual existing Qt page snapshot evaluated successfully and preserved 22/22 controls including the late control previously omitted. Agent-owned interaction after activation: PENDING. No claim of OAuth completion.

## Named browser elements 0.18.0 - 2026-11-10

Candidate 6edcc11400104c198f272642a7b60045 revision 2: tests/test_browser_selections.py and tests/test_conversations.py passed (5 tests, 2.16s). Fixtures covered stable numbers, idempotent save, persistence, Hebrew/English/name resolution, unknown-reference and duplicate-name rejection, rename, and real Conversations.submit context/image assembly without changing the user goal or idempotency. Python compilation and app.js compilation in the actual Qt renderer passed.

Deployment dd1b19b1acb649d3ab55372edf568ce7 reached ACTIVE_VERIFIED. Desktop-only restart loaded the native controls while preserving draft, attachments, conversation and browser state; both views retained GraphicsApi.Software.

Local runner task 506494d561cb4ed6b1152d683d66e970 used the real native toolbar/picker and Save buttons to create two clearly labelled Demo selections from the existing IAB. Native rename was read back through the deployed MCP adapter; MCP rename was reflected when reopening the native list. Hebrew and English instructions referencing both numbers returned both contexts. Multi-selection attached both references to the draft without changing existing attachments. Original draft was restored, and no business task was submitted. Native screenshot 3bd3fe16b50a44f599beafac61e6c8e7 was visually reviewed. The two Demo entries remain only in local state; no snapshots or private data are published.

Final review found a reference-only handoff incorrectly reserving two file slots. Candidate 9d5d060b0382480c8534bde4c8dd7f13 revision 1 corrected the count; registry tests passed (2 tests, 1.45s). Static deployment e86035dc56cb4dfbb74196c0c3834099 reached ACTIVE_VERIFIED. Actual shell reload confirmed the corrected function; a temporary five-attachment fixture accepted reference-only handoff and retained all five, then restored the original draft/attachments/scroll.

Limits: native selection/save/rename/draft and live MCP adapter paths were exercised; an autonomous model carrying out arbitrary requested website edits was not tested. New tools are not yet exposed by this existing ChatGPT session's discovery inventory; external invocation remains pending connector refresh. No claim of physical rendering-artifact resolution, arbitrary-site/iframe support, or persistent live DOM identity. No skill packages, capability mappings, renderer settings or owner security settings changed. Source version 0.18.0 is synchronized; no extra service restart for metadata alone.

## Browser annotation 0.17.0 - 2026-11-10

Candidate7fda11af464c40e7874675b578ee774e revision1: both changed JavaScript modules compiled in the actual Qt renderer. A temporary fixture in the existing IAB verified element click capture without executing its click handler, drag rectangle120x60 and Escape cleanup. Fixture removed afterwards. Existing attachment regression tests:2passed in0.12s.

Deployment402af61f51184d05948399d2acacff5b reached ACTIVE_VERIFIED. Desktop-only graceful restart preserved selected conversation, draft, attachments and IAB scroll; both actual Qt views remained GraphicsApi.Software. No Hub/Ollama task was stopped for the desktop restart.

Native acceptance used the actual UIA toolbar checkbox, CDP mouse events in the existing IAB, the native preview, UIA instruction entry and the native Attach button. Picking a real page link did not navigate. PNG and JSON appeared in the draft; prepare_attachments decoded one image and2083characters including CSS. The deployed MCP adapter listed both artifact IDs. Original draft restored; no agent task was submitted. Native preview screenshot05872dc9916047019e3bf4624e10e5ac was visually reviewed. A second native-toolbar drag produced a200x100region preview; cancelling the preview and Escape in picker mode left no overlay. Registry remained23skills/100capabilities.

One inspection script failed because a UIA automation_id was None; the feature preview was already open. The corrected script continued from that preview and passed; the pick was not repeated. Earlier model-authored implementation attempts stopped without useful code and were replaced with exact commands.

Limits: no arbitrary-site/iframe/closed-shadow-root compatibility claim; no end-to-end model execution was submitted because attachment must remain an explicit user action. The existing attachment preparation path was exercised. MCP adapter discovery passed locally, but new-tool discovery in an existing external ChatGPT session was not tested. This feature does not claim to fix intermittent physical rendering artifacts. Source0.17.0 is synchronized; runtime API version metadata awaits next normal restart.

## Skill Shops presentation 0.16.0 - 2026-11-10

The original title/icon candidate passed four catalog tests. Read-only comparison found eight repaired titles, no damaged categories, 23 packages and 100 capability IDs; versions, capability data and integrity results were unchanged. Search returned three Windows matches and category filtering returned two, then restored all 23 cards in the actual Qt shell.

Color/custom-icon candidate revision2 passed six focused tests in1.83s (test_skill_icons.py and test_skill_shops.py). Fixtures covered static SVG and dangerous-content rejection, raster normalization, persistence, API readback/reset and unknown-skill rejection. Candidate JS compiled in the real Qt renderer. Deployment4faa2824a10542e48f6b6c8b2068450d reached ACTIVE_VERIFIED and updated Hub/MCP without restarting desktop PID9608.

Native-shell validation through the local task runner observed23cards,23icons,18distinct main colors,23file inputs and0question-mark titles. Synthetic File objects were delivered to the real UI file-change handlers for PNG and SVG; both decoded and persisted. SVG survived page reload. The registered MCP adapter read the UI-saved SVG, wrote a PNG with HTTP readback, and observed the UI reset. Test icons were removed and all original defaults restored. Native screenshot d4be2e56b5a744d9be742c9ac7298009 was visually reviewed. Registry remained23installed/100mapped with23valid hashes. No installation/removal or rendering setting changes were made.

Limits: native OS file-picker interaction and refreshed external ChatGPT discovery/invocation of the new MCP tool were not tested; MCP adapter invocation used the actual deployed HTTP service. JPEG/WebP/GIF/ICO were not individually exercised in the shell. No claim of physical artifact resolution; user accepts remaining occasional artifacts for now. Version0.16.0 is synchronized in source; runtime version metadata awaits its next normal restart.

## Modal performance 0.15.5 - 2026-11-10

OpenGL user feedback: faster scrolling, but artifacts returned. Clean prior native screenshots did not establish a cure. Current actual shell reports GraphicsApi.Software in both views.

An initial inline no-blur probe was INVALID because computed blur remained 3px. Corrected CDP inspector stylesheet verified computed none: 189 requestAnimationFrame callbacks in 6049.8ms, mean32.01ms. Restoring computed blur3px reduced this to28 callbacks in6183.1ms, mean220.83ms. This supports blur as a software-mode scroll cost, not as the root cause of presentation corruption.

CSS-only deployment aa66bfc169c74da3af95a8d33c927a28 returned ACTIVE_VERIFIED. After real shell reload, computed Settings and AI backdrops were none;186callbacks in6033.1ms, mean32.44ms,p95 49.9ms. Windows category retained focus after3seconds; native wheel500 remained500 after polling. AI remained modal; resize/minimize/restore completed. Native screenshot was reviewed with no visible corruption; not long-duration physical-display proof. Skill catalog23installed/100mapped. Chat draft, selected chat, shell and IAB scroll preserved around shell restart. No new full180second idle sequence was performed after this CSS deployment; user observation remains required.

No new configurable setting added: software mode is process-only and normal startup returns to the previous automatic mode. Source version0.15.5; API metadata awaits normal restart.

## UI refresh 0.15.4 - 2026-11-10

Deployment b03fa049052e4552b5af6613fc0216b6 returned ACTIVE_VERIFIED; only hub/static/app.js was activated. Real Qt shell reload confirmed newCode=true. Before patch, identical sidebar refresh replaced chat nodes; after patch, chat/project nodes were retained. Search filtered and restored. Collapsed activity summary retained identity; opening populated 9 children. Settings/Skill Shops modal was open and scroll 400 remained 400 after 3 seconds. Native resize to 1180x850, minimize and restore completed. Captured frames showed no corruption but do not rule out presentation artifacts documented by phone. Three-minute OpenGL observation and final interaction checks are recorded separately after completion.

Candidate JavaScript parsed using Runtime.compileScript in the actual Qt renderer. Syntax-preflight regression module: 3 passed; this is tool regression evidence, not proof of UI performance or artifact resolution.

OpenGL actual rendererInterface reports GraphicsApi.OpenGL in both views; no sandbox disable, driver change or persisted rendering setting. This trial is separate from the deployed UI refresh optimization. Source version metadata 0.15.4 is synchronized; no extra restart for metadata.

Final native validation: 180.09 seconds, six scheduled screenshots, all foreground, zero input events, 2693 DOM mutations. All six frames and the AI dialog capture were visually reviewed with no visible corruption. Captures may not reveal physical presentation faults. Summed shell/child CPU averaged 15.42% of one logical core (not whole-machine percentage); this is not a controlled speed ratio against the earlier software trial. Skill Shops Windows category retained focus after three seconds; native wheel scroll 500 remained 500 across polling. AI dialog opened as a modal; Settings opened/closed; returned to selected chat with empty draft. Split view remained usable, and earlier resize/minimize/restore passed. Catalog confirms 23 installed packages and 100 mapped capabilities. User confirmation of physical artifacts and perceived scrolling speed remains pending.

## Skill Shops live completion — 2026-11-10

Guard activation and actual UI install/run/update/remove succeeded. Original 23 packages and100 mapped capabilities preserved. See docs/validation/skill-shops-live-2026-11-10.md for evidence and scope.

## Skill Shops ? 2026-11-10

Candidate revision 22: 15 focused lifecycle, API, guardrail and native authorization contract tests passed. Real installed OwnerBroker returned a verified matching authorization binding under the existing Full policy; no owner policy was changed. Final deployment and live lifecycle acceptance are recorded separately after execution; these candidate results do not imply activation.

2026-11-07 activity home: node --check hub/static/shell.js passed. On the live Hub via Codex IAB, reloaded assets, opened Home, verified 0 active / 3 requiring attention / 0 done among the latest 8, opened task details and expanded actual recorded event history. Screenshot visually checked. The UI correctly did not animate waiting_review as running. Active animation and stale-network transitions remain unverified with a live task. No service restart or model load required for this static UI change.

<!-- MCP correspondence update, 2026-11-07 -->
MCP correspondence development: tests/test_mcp_observation.py and tests/test_conversations.py: 4 passed. Tested registered MCP tool functions against persistent fixture transcript: two reads remain in one chat; cross-project binding rejected. node --check hub/static/app.js passed. These are fixture checks, not production/phone acceptance; active services still require the new code and connector schema.

## Activity indicator development — 2026-11-07

- `node --check hub/static/shell.js` passed after prominent indicator and per-task freshness changes.
- Five focused conversation/progress guard tests passed earlier in this work. These are fixtures, not image integration acceptance.
- Hub HTTP returned 200. IAB inspection encountered a stale connection-error page blocked by browser URL policy; live animation has not been visually verified in this iteration.

# Validation — 5 November 2026

## Independent contract feedback — 2026-11-07

- Same-task resume revision12 took31.77s and read all four requested ranges but emitted a broad implementation plan. Inspection found autonomous `synthesis_request` overriding the narrow director step. Fixed shared read-only fast-mode synthesis to preserve the latest step and requested ranges. Initial new fixture lacked the fast project_context action (1 failure/49 pass); corrected fixture. **50 tests passed16.23s**.
- Repeated same-task correction after the synthesis fix: revision20, **63.17s**, JSON shape now followed but semantics still fail: claims no text-image producer and incorrectly infers no text conditioning from text_encoder=None despite prompt_embeds. Sent those exact contradictions and source statements back to the independent supervisor in the existing conversation. This is not acceptance or autonomous-loop proof.

- Added source-flow `key_read` observations for loaded string-key subscripts, excluding assignments to keys and retaining enclosing conditions. `pytest tests/test_source_contracts.py tests/test_context_modes.py -q`: **49 passed in 16.82s**. Generic fixture checks direct reads versus `.get` arguments and does not infer required user inputs.
- Received a fresh independent ChatGPT contract review in the existing IAB feedback conversation. It identifies unsupported capability generalization, distinguishes defaults/validators/worker inputs, and explicitly says the earlier config excerpt is unavailable. Captured response JSON was checked for expected keys after detecting a stale clipboard capture; the corrected file is `gpt-contract-feedback.json` in the private recovery audit.
- Passed its executor instruction into the actual existing task `26e05b7347934aeaa796a50bd2da653a` through durable guidance and same-task review/resume. Source ranges/tool restrictions were selected by Codex as diagnostic controls. This is a manually relayed external review, not proof of an automatic PLAY/MCP loop. Runner result pending; no project mutation or production deployment.

## Staged extraction transport — 2026-11-07

- The first unschematized recorded-source diagnostic failed: 34.2s, only seven excerpts delivered, top-level array and incorrect field names/enum values, zero accepted components. Preserved private audit `26e05b7347934aeaa796a50bd2da653a-components.json`.
- Added bounded partitioning preserving every source line and original coordinates, explicit oversized-line failure, and opt-in engine output schema. `pytest tests/test_component_analysis.py tests/test_source_contracts.py tests/test_core.py -q`: **48 passed in 28.40s**. Coverage includes real-budget line preservation and mocked transport format forwarding; these are not autonomous semantic acceptance.
- Schema-constrained Qwen3.5:4b diagnostic completed in **139.77s**, five packets covering all 17 recorded ranges. All five returned structured JSON and stopped normally; **14/53** copied quotations matched exact delivered lines, **39** failed. A fixture was also described misleadingly as text-to-video evidence. This is a failed semantic acceptance, not a successful autonomous run. Audit: private `26e05b7347934aeaa796a50bd2da653a-components-schema.json`.
- Follow-up removes source transcription from model duties: the model cites inclusive line ranges, and the host retrieves exact original text. Five component tests passed in 0.27s, including unavailable/reversed/out-of-range rejection. Anchor diagnostic completed **32.05s**, 24 accepted and five rejected under the then-active 4000-character quote limit. The descriptions still conflate text-to-video and image-conditioned video and omit important composition details. Thus semantic acceptance remains failed. The limit was subsequently scoped to model-copied quotes only; host-retrieved text is bounded by the delivered source range. No inference rerun for this limit change.
- Qwen3.5:4b unloaded after diagnostics; Ollama returned no resident models. No GPT, Git, project mutation, production activation, runner integration or new APC reuse.

## Partial-excerpt wiring recovery — 2026-11-07

- Replayed source extraction against the prior autonomous runner's 11 Python ranges: three were unparseable as standalone excerpts. This is a measured input limitation, not proof that it caused every semantic error.
- `pytest tests/test_source_contracts.py tests/test_context_modes.py -q`: **48 passed in 15.82s**. Added complete-unit recovery fixture excluding both cut-off neighboring functions and retaining absolute lines.
- Actual fast-index expansions of `text_image.py:41–98` and `gateway.py:907–1006` now produce complete-unit metadata and 56/60 facts respectively. The former includes the observed `engine_request` call. Audit: private `partial-flow-acceptance.json`. No model inference, project mutation, production activation or end-to-end semantic success was performed in this check.

## Autonomous rerun and measured wiring — 2026-11-07

- After protecting source text from flow-metadata budget pressure, context-mode/source-contract checks: **47 passed in 15.80s**.

- Actual Engine task `26e05b7347934aeaa796a50bd2da653a`, Qwen3.5:4b, English read-only request, no director event/GPT/Git: 143.52s, waiting_review, **not accepted**. It read relevant source but proposed new text-conditioning work despite existing text encoding and missed composing existing image generation with image-to-video. Local critique also made imprecise assertions; it is not an independent oracle. Model was unloaded afterward, verified empty resident list.
- `accept_directed_context.py --autonomous` now explicitly omits director events/guidance and refuses supplied source requirements or a directed-task resume. The probe is not disguised supervised acceptance.
- New static flow extractor: `test_source_contracts`, `test_context_modes`, `test_project_context`: **56 passed in 18.75s**. Tests use unrelated report-render/delivery composition, conditional branches, keyword unpacking, incomplete excerpts, omissions and nonexecution.
- Standalone AST extraction from complete Ember function ranges produced 12/3/29/113 facts for status/create/create/main, including tokenizer and ConditioningItem calls. Private evidence: `measured-flow-probe.json`. This is extractor evidence, not model/runner acceptance of the new approach. Public deployment and full autonomous/feedback gates remain incomplete.

## MCP same-task correction — 2026-11-07

- `pytest tests/test_api.py tests/test_development_api.py tests/test_development_guidance.py tests/test_task_answer.py tests/test_play_protocol.py -q`: **48 passed in 10.96s**.
- Integration fixture calls the registered MCP correction tool through the HTTP review route, verifies queued state on the same task, original objective and tool scope preserved, stale replay rejected, and uncertain actions blocked. The test mocks enqueue; it is not live model execution.
- Current connected tool discovery still exposes submit/get/stop without the new correction tool. Production activation and end-to-end MCP acceptance remain outstanding. `git diff --check` passed with line-ending warnings only.

## Executor answer separation — 2026-11-07

- Broader bridge/core regression check: `pytest tests/test_chatgpt_bridge.py tests/test_core.py -q`: **91 passed in 39.54s**. `git diff --check` passed (line-ending warnings only).

- `test_task_answer`, `test_play_protocol`, `test_development_guidance`, `test_source_feedback`: **30 passed in 2.28s**. Covers stale answers, ambiguous/multiple JSON, duplicate keys, nonfinite constants and unchanged raw text.
- Re-read the isolated real Engine task `4b1ee9908527462d91f94b6231eeaa2c` after its recorded GPT correction: 12 unique cases, 12 correct, required fields correct. The output remains fenced JSON, so strict format compliance is not claimed. Evidence: private `same-task-correction-score.json` in the recovery audit. This is a stored-output check, not another inference or automatic PLAY/MCP acceptance.

## Independent interpretation contract — 2026-11-07

- Updated the shared PLAY/MCP supervisor instructions: independent interpretation before dispatch, original-request preservation, and evidence-based result review. No model was loaded for this change.
- `pytest tests/test_play_protocol.py tests/test_development_guidance.py tests/test_source_feedback.py -q`: **18 passed in 2.26s**. These are software checks, not proof of semantic translation quality or deployment. A new live request-normalization round-trip remains unverified.

## Latest audit checkpoint — 7 November 2026, implementation paused

- Prior pending run completed: `tests/test_core.py tests/test_context_modes.py tests/test_context_integration.py tests/test_model_context.py`: **94 passed in 43.13s**, exit 0. These are software checks, not semantic end-to-end acceptance.
- Reviewed 45 historical acceptance artifacts: 22 cancelled, 3 failed, 17 waiting_review and 3 waiting_user. These runtime states are not correctness grades. Derived inventory remains in the private local audit directory.
- Latest real directed-source trial took 27.31 seconds but missed a requested source and made premature conclusions; not accepted. Git-assisted research is separate evidence and does not establish automatic corrective feedback.
- Read-only hardware/runtime observation: RTX 3050 8192MiB, approximately 31.84GiB system RAM, Ollama 0.40.14; `/api/ps` returned no loaded models. No model was loaded for this audit.
- No new live execution or deployment was performed. The earlier QA restart was rejected by automatic approval review (`blocked by policy`); this audit did not retry it.
- Findings, limitations, primary sources and proposed controlled experiments: [recovery plan](docs/LOCAL_MODEL_RECOVERY_PLAN-2026-11-07.md). Older entries below retain their original scope and dates.

## Executed successfully

| Check | Result |
| --- | --- |
| Python test suite | 26 passed; store, API, interruption, revision control, evidence changes, path boundaries, input guards, native Qt request composition and asynchronous UI delivery |
| JavaScript syntax | `node --check hub/static/app.js` passed |
| Ollama local endpoint | Online; qwen3.5:4b available with tools and vision capabilities |
| Cold text request | `LOCAL_READY`; 69.69 seconds including about 37.72 seconds load time and initial GPU processing |
| Autonomous code task | Completed in approximately 16.37 seconds with an already-loaded model |
| Code-task artifacts | arithmetic.py and test_arithmetic.py created; five unittest tests ran and passed; exit code 0 independently read from the action log |
| Vision fixture | Red shape on left, blue circle on right, text LOCAL VISION 42 recognized, with a missing space in returned text; 13.88 seconds |
| Hub MCP | Initialize, list six tools, call get_capabilities succeeded over stdio |
| Windows-MCP | Initialize and list Snapshot tool succeeded; no UI action was executed by this probe |
| OpenCode | 1.19.5 healthy on authenticated loopback server; session creation through adapter succeeded |
| Native Windows UI | Qt offscreen rendering inspected; Hebrew glyphs corrected by explicitly loading Windows fonts; native submit payload and controls tested |
| Native UI against live service | Loaded the completed task, 6,854 characters of events, and live model readiness with no errors; rendered and inspected in `native-live-preview.png` |
| Global emergency key | Ctrl+Alt+F12 registered according to live capability endpoint; physical key delivery not tested |
| Live restart | Hub restarted after a consistent SQLite backup; completed task remained available |

Evidence is under `E:\AI\artifacts`, including `model-text-probe.json`, `vision-probe.json`, `hub-mcp-probe.json`, `windows-mcp-probe.json`, `native-app-preview.png`, and the code-task review bundle for `6e311b424edc4dfca088a371bf2e2b1d`.

## Explicitly not verified

- Desktop input against a real application/game, DPI/multi-monitor transitions, inaccessible windows, minimized/exclusive-fullscreen game capture.
- The HTTP UI's visual appearance: Codex iab and computer-use runtimes failed before initialization with `failed to prepare MXC sandbox: permission path cannot be represented losslessly`. No external browser was substituted.
- Browser support is now implemented; see the later verification below.
- Ten reboot recovery runs, Windows scheduled startup, or continuation across an actual computer reboot. No reboot was performed.
- Real SSH or service changes on a target server: none was supplied.
- The document's full 50-case evaluation, 90% production target, expert-model comparison, real-time gaming, or parity with Codex.
- Full Microsoft Agent Framework Workflow orchestration. Framework checkpoint storage is integrated; the scheduling loop is custom Python.
- Automatic delegation to OpenCode. The local server adapter was exercised for health and session creation; Hub code execution uses its own tool loop.

## Interpretation

The application is a runnable local pilot with measured code and image behavior. Its presence, installed dependencies, and unit tests do not establish universal control of arbitrary applications or games. The only measured code task here is the small arithmetic example, not a large-repository benchmark.

## Independent browser and locked session update (2026-11-05)

- 36 Python tests passed including durable desktop deferral and automatic queue resumption with simulated session transitions.
- Native unlocked fixture passed real click, Unicode typing, replacement, drag, scroll and stop checks (artifacts/desktop-acceptance/result.json). Arbitrary apps/games remain untested.
- Real local LLM browser task 25c2e25d2c2c436a857c0d1a71b10ae2 completed navigation, field fill, click and verified Saved: LOCAL_AGENT_BROWSER_OK in 16.12 seconds while the runtime was hidden and WTS reported locked/disconnected. Browser uses live DOM fallback when screenshot rendering is unavailable.
- Subsequent task ac45539e61cc42fb940c88a370baa965 performed those actions but incorrectly included the word EXACTLY in the text. Its exact-content acceptance check failed. This is a small-model instruction-following limitation, not a claim of perfect reliability.
- Background UIA fixture: SetValue verified while WTS locked=true/state=4; Invoke returned but no button click event occurred. Do not claim general native app operation while locked. Evidence: artifacts/background-accessibility.json.
- Synthetic Chrome HttpOnly cookie plus localStorage/sessionStorage transfer and extension mock tests passed. Extension has not been installed in personal Chrome and no real account login transfer has been verified.
- Screen unlock/resume tested by state simulation; no real unlock transition or reboot was forced.

- Final locked-session browser acceptance f2aca057261f40259f599b4849e6b0b4 passed exact text verification in 16.14 seconds; WTS locked=true/state=4 recorded before and after. Report: E:/AI/artifacts/agent-browser-f2aca057261f40259f599b4849e6b0b4.json.
- Product run_shell executed and verified BACKGROUND_SHELL_OK 42 with exit code 0 while WTS stayed locked/disconnected. Report: E:/AI/artifacts/locked-shell-check.json.

## Conversation interface update

44 Python tests pass, plus mobile UUID fallback and Chrome bridge JavaScript checks. Real local-model UI testing confirms two-turn recall and transcript persistence after reload. Responsive layout measured at 1440px and 390px with no horizontal overflow; offscreen Qt desktop/mobile renders inspected. File preview traversal, project notes, worktree isolation, attachment validation, schedule dispatch and emergency schedule pause have dedicated tests. Feature boundaries and official research links are in docs/UI_CAPABILITIES.md.

## Native login and bidirectional visual feedback — 6 November 2026

- 93 Python regression tests passed in 17.34 seconds. JavaScript syntax, mobile UUID fallback and extension transfer fixture tests passed. Regressions cover virtualized chat anchors, old-turn rejection, multi-stage login detection, physical input preference, duplicate image exclusion, current-attempt evidence and screenshot request repetition.
- Real Walla task `6b092360d5bb49d5bb546a03b3401648`: local semantic navigation closed an owned Edge translation popup, followed the observed `mail` hyperlink, and reached `https://friends.walla.co.il/#/login`. It used the existing tab. The visible form contains an email field and Continue button; no credentials were entered. Navigation took 7.75 seconds, excluding later local inference and final ChatGPT review. The final screenshot was visually inspected here and ChatGPT returned an explicit positive visual review. Evidence: `E:/AI/artifacts/login-navigation-acceptance.json`.
- The first screenshot test exposed an obsolete listener anchor after ChatGPT virtualized its history. Fixed recovery uses stable turn order when the stored anchor is absent; regression tests also reject older turns. A second attempt exposed repeated screenshot requests caused by re-inserting the original wording after every image. The observation message now identifies a completed action without reissuing that request.
- Clean final screenshot test `77565a08f4424c7d93043915b7db03b2`: a plain-language ChatGPT request triggered exactly one `capture_screenshot`, produced a valid original 1792×1120 PNG, delivered exactly one attachment, and received “Final screenshot captured and received.” The measured task-to-delivery interval was 9.89 seconds; request-to-delivery was 18.56 seconds, including the initial ChatGPT response. These are individual measurements, not a service-level guarantee. Evidence and hash: `E:/AI/artifacts/desktop-share-acceptance.json`.
- Model and visual assistance controls were exercised in the product's own embedded UI. Continuous mode survived reload, then smart mode was restored; no JavaScript page errors were observed. The settings screenshot was visually inspected: `E:/AI/artifacts/model-visual-settings-verified.png`. Live progress was observed in the actual desktop screenshot and the progress API returned HTTP 200 during execution.
- The app remains running with the saved ChatGPT conversation and continuous listener enabled. Fast local inference preset and smart visual assistance remain selected.

Limits: the continuous visual mode's settings persistence was tested, but a full multi-step live workflow in that mode was not run. The final live navigation used accessibility controls; physical preference has regression coverage and earlier fixture evidence, not a new general application acceptance test. Cross-device arrival was simulated by a newly submitted message in the linked web conversation, not by operating the user's phone. Existing external browser tabs were preserved. Arbitrary games/apps, native control while locked, and full Codex parity remain unverified.

## Documentation and version consolidation — 0.3.0, 6 November 2026

README now consolidates the implemented features, fixes, usage, evidence and limitations. CHANGELOG records the delivered changes; AGENTS requires release notes for future fixes, updates and upgrades. Package/source/API version consistency was checked at 0.3.0; the API imports the shared source version instead of its former 0.1.0 literal. Documentation relative links, listed source paths, UTF-8 and fenced code blocks passed checks. All 11 API tests passed in 3.45 seconds after the metadata change. The running service was not restarted for this documentation update; it loads the new version metadata on its next normal restart.

## Listener recovery and usable screenshot attachments — 0.3.1, 6 November 2026

- 101 Python tests passed in 19.07 seconds; `node --check hub/static/app.js` passed. Regression coverage includes renumbered turns after reload, an archived but unexecuted request, missing stable anchors, duplicate prevention, draft/generation/overlay guards for idle refresh, image load verification and bounded correction after a failed file-share tool call.
- The earlier turn-order recovery claim above is superseded: ChatGPT fallback turn numbers can reset on reload. Live state retained order 27 while current turns were numbered 0–5. Authorization now requires a stable message-ID anchor, with the last authorized human message as fallback when the agent feedback is absent. When neither anchor is present, execution is deferred visibly rather than granting authority based on DOM numbers.
- Idle cross-device refresh is guarded at 30 seconds without activity. Fixture tests simulate a remote arrival and draft changes immediately before refresh. Real refresh was observed in the linked conversation; the user's phone was not operated in this test.
- Live task `c139c2cbb409454ab1d3748823c0347b` executed exactly one `capture_screenshot`, registered a valid original PNG of 1792×1120 pixels (205,619 bytes), and delivered one attachment with `attachment=verified_image`. Task-to-delivery was approximately 12.48 seconds; test request-to-delivery was approximately 24.82 seconds, including the initial ChatGPT response. These measurements are not latency guarantees.
- The actual original attachment was opened in the product's embedded ChatGPT viewer: the image loaded with natural dimensions 1792×1120 and no file-load error. Its screenshot was visually inspected. Evidence: `E:/AI/artifacts/listener-recovery-acceptance.json` and `E:/AI/artifacts/listener-original-attachment-open.png`.
- A subsequent human request for a fresh desktop screenshot produced task `3cefca36164848f388d4049c710b7911`: one capture, a 204,193-byte PNG, and verified image delivery. The device used to submit that request is unknown. A further human request was then detected and dispatched without manually resetting the listener.
- The prior reported PNG itself was valid and its original attachment loaded. The additional download link generated in ChatGPT's answer failed. The bridge now directs ChatGPT to the real original attachment and checks actual image loading before reporting delivery. ChatGPT still generated an additional link during the new test, so link-generation compliance is not guaranteed; opening/downloading that extra link on the phone was not validated.
- Version 0.3.1 is loaded by the restarted hub service. The existing embedded browser process, profile and login were preserved.
# אימות 0.4.0 — 2026-11-06

- 136 בדיקות pytest עברו ב־23.05 שניות. כולל עומס בתור ללא אובדן בקשה, התחלת עבודה לפני אישור מרוחק, סינון חלון Explorer, התאוששות לשונית, הקשר מודל, פקדים מוסתרים/מכוסים, צירופים, הרחבות ומסמכים. רוב הבדיקות סינתטיות; בדיקות DOM מריצות את JavaScript האמיתי על fixtures.
- בדיקות מתאם ישירות: לשונית Qt שקרסה חזרה באותו מזהה לאחר reload. הדפסה מקורית של אתר החזירה גם PDF עם פרסומות החוסמות את התוכן; לכן אינה נחשבת הצלחה חזותית.
- PDF קריא של כתבה, שהופק ישירות במהלך פיתוח, רונדר ונבדק חזותית בשני עמודים. זהו תוצר בדיקה בלבד, ללא תמונות, ולא ביצוע של משימת המשתמש בידי הסוכן. הועבר מחוץ לתיקיית העבודה; טיוטת מסירתו בוטלה ללא שליחה.
- קובצי Word/Excel נבדקו ב־round trip סינתטי; לא נבדקו חזותית ביישומי Office. PDF עברי מעורב נבדק בנפרד. לא בוצעו בדיקת נייד, אתחול Windows או מסך נעול לעדכון זה.
- ריצת הסוכן עצמו `99117bc7aaa8454faf02c724aec838d6` בחרה את הכתבה `https://www.walla.co.il/news/breaking-news/383960340` באמצעות קישור שנצפה, הפעילה `browser_save_pdf(layout=page)`, `file_copy`, `document_read` ו־`file_share`. הפלט `E:/AI/repos/sandbox/walla-article.pdf` הוא PDF בן 3 עמודים, 4,283,988 בתים, SHA256 `a0dad32cf570a9cddad69484fde8062745ff7a949157a2a4b2aee49993e8ca1a`.
- שלושת העמודים רונדרו ונבדקו חזותית בידי המפתח (לא בידי הסוכן): הכותרת בעברית וטקסט הכתבה קריאים; קיימים גם תמונה, פרסומות ושאריות ממשק האתר. אין טענה ליצוא נקי או לעריכה מושלמת. ראיות: `E:/AI/artifacts/agent-pdf-acceptance/page-1.png`, `page-2.png`, `page-3.png`.
- ניסיון המסירה הראשון נכשל לפני שליחת ההודעה, כאשר לשונית ChatGPT ברקע הייתה בגודל אפס ושדה ההודעה לא היה נגיש. לאחר אבחון, הוסר רק צירוף הטיוטה של הניסיון הכושל, נרשמה התאמה של מצב המסירה, ומתאם Qt תוקן כללית. השירות והדפדפן הופעלו מחדש תוך שמירת הפרופיל. לא נוצר PDF חלופי ידנית ולא הורצה שוב משימת התוכן; הגשר של הסוכן חידש את מסירת הפלט הקיים.
- הודעת הסוכן `1fb80a6b-9dfb-420c-97c6-b9f2ddab6ff6` כוללת כרטיס ממשי בשם `walla-article(2).pdf`; validator הקבצים החדש עבר על ההודעה הקיימת. ChatGPT השיב שקיבל ובדק את שלושת העמודים. לא הורד הקובץ חזרה להשוואת hash, ולא נבדקה הורדה מהנייד או תקינות קישור נוסף ש־ChatGPT יצר. ראיות ממוקדות: `E:/AI/artifacts/agent-pdf-acceptance/delivery.json`.
- תיקוני התכנון, הכלים והמסירה משותפים למודלים; הקבלה האמיתית הזו בוצעה עם המודל המקומי הנבחר בלבד. אין הבטחת הצלחה בכל אתר או מודל. התאוששות מלאה ללא התערבות מפתח לאורך כל הריצה לא הוכחה, משום שהתיקונים הוחלו בין ניסיונות.
- בבדיקת מצב ההאזנה לאחר המסירה נמצא תור ישן עם הודעת `#` שתשובתה כבר טופלה. נוספה התאמה כללית המוציאה בקשה כזו מהתור ללא הרצה חוזרת; fixture כולל הוראת פעולה שכבר טופלה ומוודא שלא מתקבלת משימה נוספת.



## 0.5.0 — public MCP bridge, 6 November 2026

- Full Python suite: **141 passed in 25.78s**. `node --check hub/static/app.js` and `node tests/test_extension.cjs` passed.
- Five new regression tests cover PKCE rejection, authorization-code replay, refresh rotation, revoked access, authenticated tool discovery, redirect restrictions, signed file delivery/tampering/expiry, stable submission dispatch and strict loopback SSH forwarding. These are fixture/adapter checks, not autonomous desktop acceptance.
- Remote deployment: independent SSH user/key, loopback 18897, HTTPS virtual host `agent.178-128-45-70.sslip.io`; nginx and sshd configuration checks passed. SHA256 values of existing Ember Table/Video nginx files, SSH match file and authorized_keys were unchanged. Ember apps were not running their tunnels at inspection time; their business functions were not retested.
- Public health and both OAuth discovery documents returned HTTP 200. Unauthenticated MCP returned 401. Live OAuth used client_secret_post plus PKCE and explicit approval through the authenticated local API. Test grants were revoked after each run (HTTP 200; subsequent access HTTP 401). No user account connector was configured by this test.
- Agent-owned live acceptance via public MCP: task **213894ee63af4bd995bd1191b060b637**, saved chat **19d2852658a745b5bdedee9dc1a6347c**. Submission returned in **0.344s**; completion observed at **5.33s**. The local model called `list_files`, recorded its actual result, and entered `waiting_review`. Duplicate submission returned the same task and exactly one saved turn. No developer performed the task's file inspection on the agent's behalf.
- An earlier acceptance task also executed successfully, but the developer assertion incorrectly expected `completed` instead of the store's `complete` action state. The assertion was corrected and the acceptance rerun; this was a test error, not an agent task failure.
- Separate developer file fixture: UTF-8 Hebrew text uploaded to the local library, retrieved through MCP `get_file` and downloaded through public HTTPS. Bytes matched exactly; SHA256 **359003622272ced0fff61331bbf9c560ebc0285336d97b22f1de2878c009b3fd**. This does not test ChatGPT attachment rendering or phone downloads.
- Evidence: `E:/AI/artifacts/mcp-acceptance.json`, `E:/AI/artifacts/relay-reconnect.json`, `E:/AI/artifacts/remote-settings-review.png`, `E:/AI/state/mcp/deployment.json`. Evidence contains no OAuth tokens or root password.
- Forced termination of this integration's SSH process only: supervisor created a new SSH process and public health recovered in **6.75s**. This tests tunnel recovery, not Windows reboot or every process-crash scenario.
- Qt offscreen settings screenshot was visually inspected: Hebrew text readable, connected status and public MCP address visible. The full-size model-settings dialog remains scrollable.
- Hub port migrated to **8876**; running API reports **0.5.0**. Existing local chats, task history and browser profile retained. Tailscale phone access on the new port was not tested.
- No claim of full Codex parity, guaranteed latency, Windows locked-screen mouse control, or resolution of every existing browser-listener issue. This release adds an independent authenticated dispatch path.


## 0.5.1 — 2026-11-06
- Full suite: 144 passed in 24.79s. New regression cases cover listener timeout releasing the runner lock, short MCP completion, and an active task at the wait deadline (never reported as success).
- Original user screenshot task 8ada50f1cfd0412eb9dba90d74d06ada recovered from queued and executed capture_screenshot through Engine; PNG registered as 1562ff0dc5754e50808e87393ea97834. Delivery into the user's ChatGPT conversation has not been observed.
- Public OAuth/MCP agent-owned inspect acceptance: fcf8aa3acb7140bcbb1a149047e54b88 returned within 4.156 seconds; repeated request ID did not duplicate execution.
- Public screenshot acceptance: first capture returned within 6.813 seconds; its developer download assertion failed because compact tool evidence was a JSON string, not a dict. Corrected the acceptance parser. A second complete run 015e2244179541139b6f103d611e8723 took 20.62 seconds through result polling and verified original image download SHA256 b9ebe003a2f4e2135bc866994677a6ab6443a8b3b4711c6aa2a14c93c94d8af9. Temporary test OAuth grants revoked; user grant retained.
- Public health verified 200, version 0.5.1. Actual desktop process reports visible main-window title Local Agent — התכתבות לצד ChatGPT. Duplicate launch during startup was rejected rather than opening a competing profile; a subsequent show request succeeded. Tray icon placement within Windows overflow was not visually verified.
- Limitations: ChatGPT client must continue polling long work and call get_file for returned images. Actual user ChatGPT message rendering, phone display, reboot and locked-desktop operation not verified here. Idle observation can still delay dispatch up to its 15-second bound; timings above are measurements, not latency guarantees.
`nFinal targeted checks after preserving status publication during active jobs: 13 passed in 3.42s. Backend reloaded; public health rechecked.

## 0.5.2 — 2026-11-06
Full regression suite: 147 passed in 24.63s. New fixtures validate Hebrew/English close-request detection, rejection of observation-only completion, browser-mode tool availability, all-or-none target validation, and use of native RequestClose. Public health verified 200/version 0.5.2 after reload. Saved browser session preserved on graceful desktop restart.
Live tab closure through the user's specified ChatGPT conversation is NOT verified: Codex iab automation failed before accessing the page with MXC sandbox path error. No alternate live closure was substituted. User must send the test from that conversation; the agent records resulting actions for subsequent verification.

## 0.6.0 — 2026-11-06
149 tests passed in 26.11s. Includes mocked MCP stage notifications and notification failure isolation. Actual ChatGPT conversation could not be inspected: Codex iab automation failed initialization (MXC permission path cannot be represented losslessly), including retry after reset. ChatGPT notification rendering and visual UI acceptance remain unverified.

## 0.7.0 — 2026-11-06
151 regression tests passed in 25.68s. Agent-owned task fc8bae9a84314d9390a06febbefe4659 used agent_environment, desktop_shortcut inspect and create; recorded verified target E:\AI\Start-Local-Agent.cmd at C:\Users\MellowYak\Desktop\MellowCodex.lnk. This is actual runner acceptance, not direct adapter execution.

Launcher acceptance: normal IPC shutdown confirmed no agent window; launching the agent-created .lnk then produced a visible Local Agent window. Services remained reachable (UI HTTP 200). Launch test is direct operational verification; shortcut creation was performed by the agent runner.

## 0.8.0 - 2026-11-06
154 tests passed in 26.54s, including real native shell exit-code/output checks. Agent-owned task 6d18707632ef4271a22ddb8d6c2ca755 selected powershell and cmd, returned PS_OK and CMD_OK with exit code 0 for both. No administrator/elevation or arbitrary-command coverage claimed.

## 0.9.0 - 2026-11-06
Initial suite: 153 passed, 2 native API mocks failed after changed DLL binding; corrected mocks and reran affected application/terminal tests (7 passed) and recovery tests (5 passed). Agent-owned terminal task 167899fcaffb4b8699e540b76fa2503e observed START while running then FINISH with exit 0. Agent-owned close task 8c4310fa89f243c6a813588ed2fd54df confirmed Win32 error 5 and Task Manager remained open. No successful closure claimed. Interactive SSH/PTTY and ChatGPT client rendering unverified; not complete capabilities.

## 0.9.1 - 2026-11-06
156 tests passed in 27.94s. Agent task 54be29f60ed94c4dbce4ccdeea2703c1 used agent_environment then app_close without shell retries. Executor elevated=false; close returned Windows error 5 and remaining Task Manager window. Closure NOT completed. The restarted executor is not elevated; prior UI elevation is not proof of backend elevation.

## 0.10.0 — 2026-11-06: model memory and quick selection
- Full regression suite: 160 passed in 27.43s (installed Windows Python, elevated tool execution).
- Four mocked Ollama tests cover verified switch with saved selection, failed load retaining selection, rejection of missing models before mutation, and unload-all/reload.
- JavaScript syntax: node --check hub/static/app.js passed.
- Actual sidebar interaction, live model switching and remote ChatGPT MCP invocation are NOT yet verified. The elevated service restart was canceled at Windows UAC; running services have not loaded these changes. Requires an approved administrator restart and UI refresh.
- A failed switch can leave the old model unloaded while retaining its selection; subsequent inference reloads it. A separately configured coding model is unchanged.

## 0.10.1 — 2026-11-06
162 tests passed in 33.55s. Fixture-driven Engine task completed 35 tool steps and reached waiting_review, demonstrating removal of the 30-step cap. Silent-shell guard tests cover duplicate rejection and allowance for changed arguments/results or intervening observation. Reported VS Code task e03de96fd99a400da95dc3e465347369 was read via local diagnostics: repeated identical empty shell results, then waiting_user at 30 steps; no successful launch verified. New live agent acceptance remains pending administrator-approved service restart; no manual VS Code modification performed.

## 0.10.2 — 2026-11-06
163 tests passed in 34.11s; JavaScript syntax passed after timeline expansion-state preservation. Fixture validates active command ID, step, wait reason, expected output, unknown total and blocked-state polling. Updated old get_task polling assertion for new wait_task contract. Live checks after user reopened UI still returned 0.9.2 from backend and gateway. UAC restart returned cancellation again. Version-aware administrator startup and live MCP/UI timeline remain unverified in the running services; not claimed deployed.


0.10.3: Python compilation and PowerShell parser validation performed. Live UAC activation and restart have not yet been verified.


0.10.4 (2026-11-06): Manual unload pauses active agent jobs and persists disabled local inference until explicit load/switch. Main and coding inference respect this flag. External Ollama clients are not controlled. Live restart/VRAM acceptance pending.


0.10.5 (2026-11-06): Preserve process name when executable-path access fails. Application inventory exposes unresolved title matches and refuses verified absence/closure when identity is unresolved or close delivery failed. Generic fixture added; live application closure not yet verified.


0.11.0 (2026-11-06): Configurable screenshot transport JPEG quality (30–95) and longest edge (640–3840), default 1600/75. Settings UI and MCP screenshot_settings tool; applies to local inference images, requested screenshot exports and ChatGPT visual evidence. Originals retained for native-coordinate input. File size is content dependent; no fixed KB guarantee. Live delivery/restart acceptance pending.


Vision benchmark — 2026-11-06: Actual local Qwen screenshot feedback, one desktop capture, warmed model, two runs per variant in reverse order. Prompt differed only in trial number to reduce prefix reuse. Original 1792x1120 PNG 1,206,987 bytes: 3.010/2.947 seconds. JPEG quality35 same dimensions 143,000 bytes: 2.836/2.856 seconds. JPEG quality35 960x600 49,413 bytes: 1.538/1.463 seconds. Prompt tokens 2022/2022/632 respectively. Simple app/text-label identification only; no OCR or coordinate accuracy acceptance. Original/JPEG responses incorrectly guessed Edge/Chrome for embedded Local Agent browser. Small version recognized Local Agent but fine text visibly degrades. Raw results: E:/AI/artifacts/vision-benchmark/results.json. This does not benchmark MCP latency or prove general accuracy/speed. Settings were not changed; model unloaded afterward if initially absent.


2026-11-06 Hebrew OCR trial: qwen3.5:4b, supplied contract photo, identical transcription prompt, JPEG quality85 at 720x960,1200x1600,2880x3840. Wall times 30.89s,23.33s,25.63s; first included4.52s model load. All three outputs visibly garbled; none accepted as reliable transcription. Single run per resolution, different output token counts; not a controlled throughput comparison. Raw outputs E:/AI/artifacts/qwen-hebrew-ocr/results.json. No persistent model/image settings changed.

### 2026-11-06 Hebrew OCR diagnostics (0.12.0)
- Qwen + Tesseract draft: 21.78s, failed exact transcription.
- Hebrew specialist CPU: 7.15s original; 7.12s geometrically rectified; 7.46s larger detector input. Larger detector did not consistently improve quality.
- Final adapter: 7.07s including model initialization/recognition/layout processing (subprocess overhead excluded). Output readable, with remaining character and ordering errors; no numerical accuracy score or perfect-transcription claim. Original photo remained unchanged.
- `pytest tests/test_image_ocr.py -q`: 2 passed (0.23s), missing-engine and workspace-boundary checks.
- Full ToolRunner attempt canceled after initialization stalled before producing artifacts. Direct adapter succeeded; this is NOT agent end-to-end acceptance.
- Results: E:/AI/artifacts/qwen-hebrew-ocr/readable.html, readable.txt; machine evidence: E:/AI/artifacts/hebrew-ocr-acceptance/.


### 0.13.0 visual assistance
- Four isolated tests passed: destination-specific dimensions and unchanged originals, OCR opt-in/cache/evidence labeling, existing OCR adapter tests (0.80 seconds).
- compileall hub passed. Broader visual recovery tests stalled in desktop-dependent ToolRunner construction and were interrupted; not counted as passing.
- Live process restart, visual UI inspection, OCR/ChatGPT correction roundtrip, and MCP callback behavior have not been validated. No end-to-end success claim.

### Live agent acceptance — 2026-11-06, document/UI follow-up
- Submitted the actual user-provided Hebrew photograph as `visual-document-test.jpg` in the sandbox workspace through MCP, task `d617de58d32249ee97ec46163b91c33b`.
- FAILED: running agent tried document_read (PDF/DOCX/XLSX only), searched for OCR, then repeated a PowerShell 5-incompatible `||` command. State waiting_user after six actions. No transcription or visual comparison completed; image_ocr was not invoked.
- Requested service version alignment through the existing launcher; Windows UAC approval pending. No updated-runtime success claimed.
- Independent computer-use initialization failed with `failed to prepare MXC sandbox: permission path cannot be represented losslessly`. Random-window visual acceptance has not yet run.


## OCR-on / ChatGPT-off actual task-runner acceptance — 2026-11-06

- Successful image_ocr calls now attach the original image through the configured local image transport to the next model turn. OCR remains supplementary, untrusted evidence. This applies to all supported local models and workspace images.
- Added scripts/ocr_agent_acceptance.py for real local task-runner document acceptance, retaining actions/results in an isolated persistent store.
- Actual Qwen 3.5 4B test with OCR on and ChatGPT feedback off: 23.39 seconds after image delivery fix (20.58 seconds before). Recognized a rental agreement but retained character and reading-order errors in clauses 16–17; full transcription accuracy did NOT pass.
- Running service observed at 0.10.5; this acceptance used the updated on-disk engine, not that older service.

Task: 67e7ec46b3ae493d9a138d4ec6099fb0. Action log contains image_ocr only; no ChatGPT calls. Report: E:/AI/artifacts/ocr-agent-acceptance.json. Source comparison found במחסך instead of במחסן and misplaced words in the final sentence of clause 16. Model output also ended mid-sentence. No desktop UI or live MCP acceptance is claimed.

## 0.13.3 desktop-independent OCR regression
Three tests passed in 0.33s with normal local execution. OCR worker is mocked; the desktop stub rejects every desktop query except the global stop flag. Python compilation passed. Sandbox test run stalled after two tests; this is not locked-Windows acceptance. Background replanning and live service activation have not been verified end-to-end.

## 0.13.4 background recovery — 2026-11-07
Controlled real-runner test 69ce53f4afb84056b0bc56c850292f9d: initial model/tool desktop call injected as unavailable, then real Qwen and real OCR. Actions observe_screen (deferred), image_ocr; waiting_review after 23.39 seconds. No ChatGPT call. Recovery passed; Hebrew transcription retains errors. Not a real Windows-lock acceptance. Initial core run: 22 passed, two fixture failures (user feedback setting and invalid image bytes); fixtures isolated/corrected without changing live settings.

Final targeted regressions: 25 passed in 12.92 seconds (core task runner and OCR adapter). Launcher activation requested; Windows UAC pending at time of recording.

## Requested repeat OCR acceptance — 2026-11-07
Actual updated engine, no injected calls/failures, task b773723229ce44d5a22dfade4936eb43. OCR on; ChatGPT feedback off. image_ocr succeeded, then model attempted read_file on the JPEG (too large), then on generated OCR txt/json outside workspace (correctly denied). waiting_user after 26.36 seconds. End-to-end acceptance FAILED despite successful OCR. Live hub and gateway still 0.10.5; prior launcher remains waiting. Report E:/AI/artifacts/ocr-agent-acceptance.json. No real locked-session acceptance claimed.

## 2026-11-07 — ongoing OCR acceptance

- 31 targeted unit tests passed before the latest two-recognizer worker change (not desktop acceptance).
- Real Qwen task f36e844d14a64e84b55d47beeee75382: 44.2 seconds, three image_ocr calls, readable ordering but a remaining final-letter error.
- Real Qwen task 1551e1f5c15d491fb2d328ec92f3dbe3: 180-second timeout after 19 OCR calls with repeated crops; not successful. ChatGPT feedback disabled.
- Real session diagnostic reported locked=true, interactive=false. Existing image reading does not verify live window capture or input under lock.

## 2026-11-07 background capture development
- 14 focused fixture tests passed: desktop guards/background selection/GDI fallback, source-region offsets and bounds, model context.
- Actual agent test e30043d0d94b4a5290a16e2d4c9743c4 reached list_windows/window_inspect but failed at context-budget handling in 12.89s; not a successful visual acceptance.
- Post-reboot MCP task 03c281ed868b425081e279c46c755ca2 returned a real two-monitor desktop screenshot (86,635 bytes JPEG); Windows was unlocked. This does not establish locked-session support.
- Earlier document agent tests 50e30d9c32c1467b925365c787ca76b9 and 5002b9b609af435ea8fd3f89caebbbe0 returned readable clauses 16–17 with punctuation omissions, in 36.06s/34.84s respectively, without ChatGPT feedback.
- Changes remain Unreleased pending live acceptance and deployment; fixture success is not locked-desktop acceptance.
`n- Actual agent b2dcb851e91043abaf12651be391c4ef captured the non-foreground Local Agent window with target-window-printwindow, no physical input, in 21.58s. Returned image visually inspected: actual application content, 83,976-byte JPEG. Windows remained unlocked; this validates background-window rendering, not locked-session acceptance. The broader desktop/visual/OCR test run stalled and was interrupted; no pass claimed for that run.

## 2026-11-07 tabbed application diagnosis
- Historical task 2933ce45938f4f41ae947bd936099a2a contained dozens of repeated coordinate clicks. Delivery of input was mistaken for progress.
- Live read-only task dc379e2e62c8496fbc0a41a139bf2b7d (15.28s) exposed a context-loss bug: UIA recorded 16 tabs and the last selected jokes-notepad.txt, but model reported two inactive tabs. Selected-tab prioritization and explicit summary added.
- 17 targeted fixture tests passed, including selected-last-tab retention, repeated-input blocking, capture regions, and desktop guards.
- First live writing acceptance 8f5867378a28445abc63db1de172d987 failed in 63.92s: invalid coordinates and unsupported UIA click spelling. Not claimed successful. UIA click alias added before retry.
- Shared typing regression tests validate Hebrew, newline key events and intact emoji surrogate pairs. 18 focused tests passed. Further live retries remained unsuccessful; deployment is not yet claimed.

- 0.14.0: live local-agent task 09adc2beab4c447194821c52472bdfa5 succeeded in 16.89s using window_new_document and capture_screenshot. Three Hebrew jokes and line breaks matched UIA readback; final image visually checked, no blocking error dialog. Existing tabs preserved; test-created tabs remain open. 20 focused tests passed in elevated Windows environment; sandbox test run stalled. Other editors and locked-session interactive input remain unverified.

## 2026-11-07 — APC context foundation (development)

18 tests passed: test_project_context, test_model_memory, test_model_context, test_extensions_documents. Synthetic fixtures verify source freshness, annotation persistence, multilingual retrieval, scope exclusions, AST relationships, idempotent APC metadata import and recovery. UI/runtime additions followed this run and require new validation. Live model/UI/MCP acceptance remains pending.

Practical context acceptance and failed-attempt analysis are recorded in docs/DEVELOPMENT_IMPLEMENTATION_STATUS.md. Real model run used search/expand/related and passed the unchanged synthetic test. IAB UI search and annotations verified on isolated service. Public connector acceptance still pending.
# Plan reconciliation audit — 2026-11-07 (development source)

- Read original Codex chat `01a11fa8-42ea-71c1-9f92-7ade0ca7c9f9` (בנה את מערכת Ember Table), technical plan/mirror, handoff and source. No Ember product changes.
- Rechecked 24 pinned APC hashes and 142 source ZIP entries: all match. Persistent backup hashes match; both SQLite backup integrity checks return ok. Manifest-listed hub.sqlite3-wal/shm are absent; full application restore drill remains unverified.
- In isolated LOCAL_AGENT_ROOT, ran `python -m pytest tests/test_project_context.py tests/test_context_integration.py tests/test_core.py tests/test_model_context.py -q -p no:cacheprovider`: initially **35 passed, 1 failed in 16.89s** (missing context.register_tool). After completing all three locale descriptions in en/he/ru: **36 passed in 16.49s**. Fresh isolated `import hub.mcp_gateway` succeeds.
- Disposable fixtures reproduced four open gaps: disabled setting still schedules a scan; a request during an active scan loses its immediate follow-up; preserved-size/mtime edits leave search stale; long optional notes can omit required constraints from overview. Evidence and harness: `E:/AI/audits/plan-reconciliation-20261107/findings.json` and `probes.py`.
- Reread historical real Engine actions in context-acceptance-20261107-c: successful source retrieval/edit and pytest exit 0, with two recovered tool errors and final waiting_review. This is reused historical evidence, not a new acceptance run.
- No model inference, UI/browser session, fresh public ChatGPT acceptance, service restart, deployment or version release in this audit. Current exposed connector inventory has seven legacy task/chat/file tools and no context/index tools. Source registration and public discovery remain distinct.


## Index queue lifecycle — 2026-11-07

11 tests passed in 3.58s: test_context_indexing, test_project_context, test_context_integration. New cases exercise settings without scanning, explicit refresh while disabled, a concurrent request during a scan, and retry after failure. Fixture evidence only; cancellation/shutdown live acceptance and UI/MCP/agent activation remain pending.

### Active implementation: context and local indexing tools — 2026-11-07

- Required constraints are separated from optional annotation notes and pinned in the fixed model packet; oversized required data raises an explicit limit.
- Refresh now detects same-size/same-mtime changes using content hashes and extractor identity, and refuses missing roots before deletion reconciliation. This correctness-first implementation rereads contents on refresh; incremental performance optimization remains open.
- Local task tools now expose current-project index requests/status/background settings through the existing shared queue. The UI shows readable source/search/relations, optional technical JSON and background status/settings. Practical UI acceptance remains pending.
- 42 focused tests passed in 18.99s before the final fixed-packet/UI addition; 15 context/integration/indexing tests passed in 13.39s afterward. JS syntax check passed.
- Real isolated Engine run de0d65b8ed6746e6957d4cf123d95610 used context_search/expand/related, edited billing.py, preserved its test and ran pytest successfully in 34.38s. Final state waiting_review. Evidence: E:/AI/audits/context-live-20261107-resumed/acceptance.json. Ollama reported no loaded models afterward. This validates a narrow real-agent repair, not all plan phases.
- No production restart or release. Phase 1 and all subsequent completion gates remain active work.

### Continuing Phase 2 foundation — 2026-11-07

APC design contracts from project_connection.php (source/work location separation) and project_source_history.php (content identity/staging) informed a new Python candidate prototype. No PHP copied. Added manifest candidate creation, base-hash and revision checked staged snapshots, typed patch/work packet contracts, task/workspace binding and durable candidate events. Three fixture tests passed in 0.49s. This is not an integrated coding worker or activation system; caller serialization is provided by the Development service and cross-process fencing remains pending.

Current Phase 1 evidence: real Engine de0d65b8ed6746e6957d4cf123d95610 completed a narrow repair in 34.38s, test unchanged, local model unloaded. IAB isolated port 18976 verified folder registration, automatic scan, readable map/search/source, background setting disable and persistence after reload. Disposable restore drill restored 142 files and two SQLite databases with integrity ok (E:/AI/audits/restore-drill-20261107/result.json). This does not verify production activation.

Active temporary UI server: PID 8044, port18976, isolated root E:/AI/audits/context-ui-resumed-20261107; exec session72874. Stop only this owned server after remaining UI tests. No production restart. Full-plan implementation continues; do not mark phases 1–5 complete.


### Candidate execution and direct facade — 2026-11-07

- Added candidate_test with explicit revision, argv-based pytest, environment allowlist, bounded output, timeout/process cleanup, before/after hashes and durable evidence. This is trusted same-account execution, not an OS sandbox.
- Added candidate_diff against the original snapshot and validation that a manifest cannot redirect the revision directory. Local tools, authenticated HTTP routes and MCP registrations share Development; public connector deployment remains pending.
- Real Engine task 13617df2c83f4f0cb8da7020e1de4a8c used candidate_create/inspect/patch/test with Qwen3.5:4b in 31.03s. Test passed at candidate revision 1; original source and original test remained unchanged. Full action records were inspected. Final task state waiting_review; no activation. Evidence E:/AI/audits/candidate-live-20261107/acceptance.json. Ollama empty after unload.
- Latest focused run: 12 fixture tests passed in 5.58s (development API/workspaces/context integration). HTTP and MCP imports passed. Earlier broad run had 36 passes and one test-placement NameError; corrected, then reran affected tests successfully. This is not full QA/QC.
- APC attribution remains source/work separation and source-history hash contracts, implemented in Python; no PHP execution. Cross-process fencing, full work packets/guidance, Git candidates, UI development review, resource/model management, Guardian and public ChatGPT acceptance are still pending.


### Guidance and review UI continuation — 2026-11-07

- Added durable revision/consumer-epoch fenced task_guide/task_guidance_status HTTP/MCP paths. Guidance is included in fixed model context; receipt/in-packet events explicitly do not prove execution. Required-tool evidence gates finalization with bounded correction attempts.
- Real first guidance run dd022b291ab842d6a0e72ef05b289ef7 received guidance but skipped candidate_diff. Kept failure evidence. After adding explicit evidence requirements, run 32a4df880c3b48d1b61ae77eb3504888 used candidate_create/patch/test/diff in 41.56s, preserving live source/tests, waiting_review. Two recovered test selector errors are in full actions; runner now accepts validated file.py::test_function selectors (9 focused tests passed in 4.11s).
- Guidance/core/API tests: 33 passed in 18.90s. Model protocol/core/API tests: 31 passed in 15.56s. Protocol adapter accepts only whole-response, catalog/schema-valid legacy JSON tool envelopes, never calls extracted from prose.
- Qwen2.5-Coder7B benchmark failed as director: first run 8ef824d718624f87aafd924b38d498a2 emitted textual tool JSON (33.62s). Adapter run eef8221e6cfb49158c7ade238851b62e executed create/diff but skipped patch/test (10.91s). Neither is a success; model remains non-default. Both unloaded their model afterward. Do not compare failure timings as equivalent performance.
- IAB actual review on isolated port18977 displayed candidate revision, original objective and unified diff. Fixed RTL code rendering after screenshot inspection. Proof E:/AI/audits/candidate-guidance-verified-20261107/development-review.jpg. Guidance submission through this UI is still untested.
- Old isolated UI server8044/18976 stopped after identity verification. New test server PID15956, exec84297, port18977 uses candidate-guidance-verified audit state. Production unchanged.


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
### Development continuation — 2026-11-07: coding worker and Hugging Face

- Agent-owned required worker task 80f93df5db2248d19f9360ea7995be96 passed in 36.24s, using candidate_create/candidate_repair/candidate_diff with no tool errors. Original code/tests preserved; worker tests verified; final waiting_review, no activation. Evidence: E:/AI/audits/coding-worker-engine-required-20261107/acceptance.json. Supersedes pending worker acceptance, not full plan completion.
- Provider/catalog fixtures: 5 passed in 0.91s. Catalog/context integration: 7 passed in 7.12s.
- Actual IAB on isolated API18980 searched Qwen's public Hugging Face repository, inspected license/files, installed qwen2.5-coder-0.5b-instruct-q4_k_m.gguf (491400064 source bytes), observed installed/verified, and recorded zero resident models afterward. Evidence E:/AI/audits/model-hf-ui-20261107/installation-evidence.json and catalog-hf-ui.png. This is a fresh provider download, not a local model inference test. Production unchanged.


## 2026-11-07 — conversation continuity and ongoing product QA
- 34 conversation/model-context/core fixtures passed in 21.75s; 25 API/memory/Guardian/job fixtures passed in 11.13s. These are fixtures, not public connector acceptance.
- Real Qwen3.5:4b Engine recall: 22 seeded prior turns, required fact in turn 4 outside the latest-12 seed. Model called conversation_history and returned the exact Hebrew identifier in 9.19 seconds. Evidence: E:/AI/audits/conversation-memory-live-20261107/acceptance.json. Models unloaded afterward. This is narrow recall acceptance, not a year-long workload benchmark.
- IAB port18981: settings category navigation, safe Markdown display, memory dialog, pagination from10 to20 turns, saving continuity note revision1 and reopening with the same text succeeded. Proof: E:/AI/audits/conversation-memory-live-20261107/continuity-ui.png. Other menus and native browser remain under QA.
- Earlier scoped-worker context-window failure was corrected with task-scoped tool groups. Real task7c047b4cd97641a8b378dc83691400ee completed required repair/diff/tests in29.14s with original source/tests preserved (worker-tool-discovery-20261107).
- Guardian Engine acceptance819ebac5b4234192a6a9bec884e76a8f failed after81.98s; retry ef35dc80a8194657b93546b5fa4c14ff exceeded420s while repeatedly observing stale index status. Both are failures, not verified deployment. The direct-refresh status bug was repaired; a new isolated run is in progress.
- Full earlier suite252 passed/1 fixture failure in56.23s; settings fake-client preflight fixture corrected and focused tests passed. Full latest suite still required.

2026-11-07 continuation: Python compilation succeeded for browser extension/view/IPC callers, API, gateway and tool registry. Seven session-transfer/conversation-memory regression tests passed in 5.26 seconds. This does not validate extension lifecycle, browser visual appearance, Chrome import on a real account or public MCP availability.

- Nine memory-review, conversation-history and session-transfer regression tests passed in 6.03 seconds. Review coverage includes disabled default, persistence, missing-context downgrade, replay protection, cross-chat isolation and stale-source rejection. These are fixture tests, not ChatGPT acceptance.
- Qt extension installation returned a real installed/disabled record. Enabling a minimal Manifest V3 extension exited the isolated process with code 1 in repeated direct Qt and view-backed probes, before returning from setExtensionEnabled. Full lifecycle failed; shared enable action is blocked.
- Real Guardian Engine acceptance task 30fe4b6a36794af989245c96a343a5a3 exceeded 420 seconds, paused, repeated list_files after candidate_repair, and did not activate a release. Original source preserved; Ollama models unloaded. Evidence: E:/AI/audits/guardian-engine-statefixed-20261107/acceptance.json.

- IAB on isolated port 18981 saved optional memory feedback enabled with MCP preference and displayed the saved state. Proof: E:/AI/audits/conversation-memory-live-20261107/memory-feedback-ui.png. Registered MCP Python adapters made real HTTP requests to the same server, read those settings, submitted and retrieved a source-bound review; false context availability correctly produced unavailable. Evidence: memory-review-mcp-adapter.json. This is adapter/UI parity, not a fresh public ChatGPT connector test.

- Real memory-feedback Engine run b returned the correct name in 14.52 seconds and invoked both tools, but independent action-log inspection found the wrong source task in its review packet. This run is NOT accepted; independent-review.json corrects the weak tool-presence-only script verdict. Added exact evidence_quote validation and a source-excerpt acceptance check; rerun pending.

- Real local Engine memory-feedback run d completed in 26.11 seconds, recovered after a deliberately rejected mismatched source ID, requested review with the correct original Hebrew quote, and accurately reported pending MCP feedback. Correct answer and source packet were inspected independently; Ollama ended empty. Evidence: E:/AI/audits/memory-feedback-engine-20261107-d/acceptance.json. This verifies local retrieval/request/fallback, not an actual ChatGPT response. Latest seven focused memory/coding-worker tests passed in 8.43 seconds; preceding 14 API/coding/memory/session tests passed in 19.10 seconds.

- Full suite snapshot: 270 tests passed in 66.97 seconds. Later conversation-submit scalability changes separately passed 11 conversation/recovery/memory tests in 6.44 seconds and three history tests in 6.78 seconds. Full suite must be rerun after final remaining edits.
- Synthetic 10,000-turn storage benchmark retained all 10,001 turns after a new request: literal search 0.080 s, submit 0.110 s, DB 104,927,232 bytes. E:/AI/audits/memory-scale-20261107/benchmark.json. This measures storage/dispatch, not year-long model reasoning quality.

2026-11-07 Guardian real Engine acceptance: task cefcb9828d824ebaba204a7285828c23 reached waiting_review with patch-worker ACTIVE_VERIFIED, 174.69 seconds and 60-second stabilization; original source preserved, resident models empty. Evidence: E:/AI/audits/guardian-engine-syntaxretry-20261107/acceptance.json. This is an isolated patch-worker activation, not full-app production acceptance.

2026-11-07 Memory-feedback adapter verification: 8 tests passed in 4.05s covering prompt return of pending reviews, current deduplicated replies, and MCP functions using the authenticated HTTP service with shared persisted settings. Missing original context downgraded an attempted confirmation to unavailable; original history unchanged. This is adapter integration, not a live ChatGPT response.

2026-11-07 Full regression after memory source binding, chronological fallback, worker Python preflight and MCP review observation: 273 passed in 69.52s. The subsequently added authenticated HTTP/MCP integration test passed in the separate eight-test run (4.05s). No production deployment.

2026-11-07 Conversation viewport: 17 tests passed/20.11s (conversation memory and HTTP API). IAB isolated port18982 with 65 synthetic retained turns: observed pages35–64,5–34,0–4, expanded first-turn history_probe evidence sequence0, returned to35–64. Screenshot E:/AI/audits/conversation-pagination-20261107/history-oldest.png. This is UI history navigation, not new model recall acceptance. ServerPID7448/session11323 remains isolated. Initial attempt to share18981 state correctly failed the exclusive owner lock; new root used.

Decision anchors: first regression run19passed/1failed because the test attempted unsupported Store.update(goal); changed test to simulate external DB corruption explicitly. Rerun7passed/26.38s. Real Engine trial13.22+18.47+12.91s FAILED: wrong source ID rejected, zero cursor produced empty list, final falsely claimed missing history. Corrected current-task identity in continuity and zero-as-start cursor; real rerun pending. Models unloaded after failed trial.

2026-11-07 Real decision-continuity Engine acceptance passed: conversation-anchors-engine-20261107-b/acceptance.json. Three independent Engine turns took12.05s/9.56s/8.47s. Model stored the first exact user quote, linked a later correction after20 filler turns, then recalled both current and former names after another20 fillers from the saved source-bound anchors. Inspected actions confirm writes/read and supersession link. Both sources preserved, resident models empty. This proves this scenario, not arbitrary year-long semantic recall or public ChatGPT feedback. Focused conversation/MCP wait tests12passed/18.38s.

2026-11-07 Live ChatGPT memory feedback: in the user-authorized original conversation, Codex IAB sent a source-quotation review about the Notepad-window-only screenshot request. ChatGPT returned matching review_id, confirmed/context_available=true and explicitly limited its finding to the historical request. Saved raw reply, screenshot and verified persisted annotation in E:/AI/audits/chatgpt-memory-feedback-live-20261107. The shared parser/service accepted it and original history was unchanged. Transport was manual Codex IAB, NOT the local agent automatic browser dispatch and NOT public MCP acceptance. Correlation regression tests10passed/4.10s, including wrong/missing review ID, invalid boolean and non-object JSON.

2026-11-07 Real Engine feedback continuity: E:/AI/audits/chatgpt-memory-feedback-live-20261107/engine-continuity.json. Qwen used conversation_memory_reviews to read the actual IAB-acquired ChatGPT reply, returned window-only screenshot scope and explicitly said feedback does not prove desktop execution.14.66s, waiting_review, resident models empty. This verifies consumption of real feedback, NOT automatic outbound dispatch. Nine focused memory/history tests passed16.22s before the final status-refresh edit; UI feedback-history rendering and public connector remain unverified.

2026-11-07 IAB UI feedback evidence: isolated18983/PID23808 (session30352) using SQLite backup of the live-feedback audit store, not production. Opened memory/history dialog, observed confirmed feedback/exact source quote and expanded original-source content successfully. Screenshot E:/AI/audits/feedback-ui-20261107/feedback-source.png. User-facing history kept intact; no model loaded.

2026-11-07 Full regression after feedback history/context propagation, decision anchors, viewport paging and fresh final-review state:278passed/77.44s. No production rollout; automatic local-browser outbound feedback and fresh public MCP remain acceptance gates.
# Memory-feedback flag validation — 2026-11-07 (Unreleased)

Shared service rejects string/numeric/container values for context availability and enabling feedback; invalid replies preserve pending status and original source. `tests/test_memory_review.py`: 17 passed in 4.65s. `tests/test_api.py tests/test_dispatch_wait.py`: 20 passed in 8.15s. These are fixture/API adapter tests, not automatic live ChatGPT/MCP deployment acceptance. No production restart performed.

# Long-history retrieval and cursor integrity — 2026-11-07 (Unreleased)

Real Engine recall from1,000 synthetic turns and26 anchors FAILED (11.64s,10.91s) in conversation-long-recall-20261107 and conversation-long-recall-20261107-b. Source IDs/codes absent from initial packet; action logs confirm insufficient retrieval and unrelated acknowledgement, so neither result qualifies as success. Models unloaded after each. Generic guidance insufficient. Source-preserving cursor regression plus API/conversation/wait tests:26passed25.44s. Automatic public connector and broader continuity remain unverified.

# Indexed decision recall — 2026-11-07 (Unreleased)

Full regression after indexed retrieval/audit changes:297passed94.57s. Unit/adapter success does not override the independently observed d answer failure.

Audit-event retest d took14.88s and returned correct codes with logged source IDs, but independent answer review FAILED: final sentence invented removal of the correction. Evidence conversation-long-recall-20261107-d/independent-review.json. Verifier now reports retrieval_verified separately and leaves overall verified unset until independent review; keyword/source checks alone do not certify answer correctness. This semantic failure remains open.

Real Engine acceptance conversation-long-recall-20261107-c passed11.30s:1,000 synthetic turns,26 anchors, requested codes absent from recent-eight packet, automatic source retrieval supplied original and correction with source IDs, answer correctly identified both. No remote feedback used. Model unloaded. This supersedes failure for this fixture only, not all semantic continuity.47 focused conversation/memory/context/API fixtures passed27.29s, including correction-chain expansion when correction omits subject, chat isolation, stale source and existing-anchor index migration. Audit-event retest pending.

# Historical report provenance — 2026-11-07 (Unreleased)

conversation-long-recall-20261107-e:12.14s, real Engine used conversation_memory_reviews and conversation_history; final codes and source positions137/413 match actual records, independent-review.json passed. Original replies preserved. conversation-unanchored-recall-20261107:29.11s FAILED; phrases with Hebrew article differences returned chronological fallback, then model confused history reading with forbidden desktop input. Failure preserved and models unloaded.19 conversation/context fixtures passed17.40s;20 API/wait fixtures passed8.28s before schema-message wording change. Whole continuity/public transports remain incomplete.

# Unanchored request retrieval — 2026-11-07 (Unreleased)

Added native Hub FTS5 original-request index, migration/triggers, chronological exact+token candidate union and per-record source roles. No APC code reused.38 focused memory/review/API tests passed27.47s before role labels;20 conversation/model-context tests passed17.33s afterward, including exact later question not hiding older approximate sources, page traversal, chat isolation and source update.

Real Engine conversation-unanchored-recall-20261107-b retrieved correct IDs10.05s but independent review FAILED speaker attribution and language. c retrieved both IDs13.33s but reversed current/old in final answer despite quoting correct chronology. Both independent-review.json files reject overall success. Models unloaded. Next required work: validate claims against retrieved sources/chronology before finalization; do not continue optimizing retrieval alone or treating keyword hits as answer correctness. Public automatic feedback/deployment remains unverified.

# Local historical-answer review — 2026-11-07 (Unreleased)

Added bounded source-only extraction, exact quote/ID validation and up to three review attempts using the already selected model. Same-model review is not independent proof. Two real trials incorrectly approved reversed drafts; independent-review.json marks both failed (conversation-unanchored-review-20261107 and -b). Pure history tasks now review and return the separately source-derived answer instead. Real Engine -c26.51s passed independent factual review: correct current/former codes, original quotations, chronology and distinction between questions and corrections. Terminology still says attached documents instead of conversation sources. Model unloaded; no GPT contacted.23 latest review/conversation/context/wait fixtures passed4.00s;17 earlier review/API fixtures passed6.11s. No public connector or universal recall claim.


### PLAY connection development QA - 2026-11-07
- Focused bridge/transcript/protocol/API run:42passed12.27s, before final new-conversation endpoint/test. JavaScript syntax checks passed before the last UI refinement.
- Actual Codex IAB UI, isolated root E:/AI/audits/play-ui-20261107, API18984: observed empty dialog caused by detached controls; repaired shell initialization, reopened PLAY/MCP panels, added an isolated project, saved a synthetic ChatGPT URL with MCP preference and favorite, reloaded and observed all three persisted. This is UI/settings acceptance, not a connection to that synthetic URL.
- Public connector discovery still exposes seven older tools. New connection/memory tools are not yet accepted publicly. No production restart or model load. New-conversation setup and hidden-pane traffic still need actual native agent browser validation.

2026-11-07 latest validation: full regression306passed95.20s; subsequent focused bridge/API/protocol run43passed23.91s includes the newest new-conversation bootstrap fixture. Full-suite collection preceded that one added test. Both runs exited0. Actual automatic browser/public connector acceptance still pending.

2026-11-07 update: added native AI connection catalog/cards for ChatGPT (Web PLAY/MCP), with Claude/DeepSeek explicitly not implemented. Reviewed APC browser/local-bridge candidates in docs/APC_BRIDGE_REUSE_REVIEW.md and manifest; no bridge code port claimed. Latest44 focused tests passed13.00s before connector catalog addition. Live isolated PLAY setup reached loading/not-ready error; fixed visible opening/attention status and45-second setup bound. Signed-in native bootstrap remains unverified.

## Browser chrome and connection QA — 2026-11-07 (Unreleased)
58 focused tests passed in 16.51s: API, browser UI queue, ChatGPT bridge, PLAY protocol, bridge transcript, browser input and DOM. JavaScript syntax and Python compilation passed. This is not a new full-suite result.
Offline Qt fixture used the real BrowserView under an inherited dark parent stylesheet; widths 480 and 820 verified painted light chrome, in-bounds toolbar controls and retained menu actions. Artifacts: E:/AI/audits/browser-chrome-20261107/chrome-480.png, chrome-820.png, render-evidence.json. These are offline widget renders, not live desktop or website acceptance.
Actual Codex IAB checked QA port 18984: selecting the ChatGPT tab updated the live frame/address after the serialization repair; a 700px viewport showed the model name on one line; the login-required probe remained visible during polling. Screenshots: sidebar-700.png and play-login-required.png in the same audit directory. Viewport override was reset afterward. The isolated native window was shown using the product browser control. Signed-in PLAY bootstrap/ACK and public MCP acceptance were not performed; the isolated profile is logged out. No production restart or new APC bridge code integration.

2026-11-07 saved-tab restoration:31 bridge/transcript/PLAY tests passed6.00s. Added fixture proving existing-tab login/loading failures raise the observed reason and show the existing tab rather than report successful restoration. This is regression evidence, not live authenticated PLAY acceptance. Production unchanged.

2026-11-07 uncertain handoff continuity:50 bridge/transcript/protocol/API tests passed13.31s. Fixture persisted an uncertain send, stopped/reloaded controller, attempted chat switch and new listen, verified both blocked before browser access and retained state/transcript. Original context remains accessible. Live authenticated acceptance remains pending.

2026-11-07 full regression completed:315 passed85.35s, exit0 (session6559). Actual IAB after user login: connection probe changed to ready. Clicked new PLAY conversation; observed sending state. Delivery/remote reply not yet verified. Transport tab selection was also observed updating saved-route selector in IAB. Production unchanged.

2026-11-07 actual PLAY bootstrap: after user login, IAB probe ready; new conversation sent instructions and displayed actual ChatGPT acknowledgment (12:38:47). Screenshot browser-chrome-20261107/play-live-bootstrap.png. Additional local conversation appeared during temporary-to-final remote URL transition; linking/deduplication gate remains open. No computer-action/hidden-pane success claimed.

2026-11-07 provisional URL fix:32 bridge/transcript tests passed6.92s. Fixture tests same-tab + matching new outbound message, rejects unrelated text/other tab, preserves pending text and restores permanent binding from disk. Full315-test run preceded this edit. Live bootstrap previously exposed duplicate local chat; post-fix live repeat required.

2026-11-07 post-fix live PLAY attempt failed before submission (busy or unsent draft). No pending outbound message recorded. Existing draft preserved/no resend. Screenshot E:/AI/audits/browser-chrome-20261107/play-draft-blocked.png. This does not verify provisional URL migration; it remains a release gate. Isolated API now5744/18984, native profile retained, production unchanged.

2026-11-07 preflight diagnostics:51 bridge/transcript/API tests passed13.63s;26 bridge tests passed5.59s after final metadata correction. Fixture verifies draft vs generation rejection before composer access, no pending send, not_sent classification, and preservation of uncertain status for submission timeout. This is fixture evidence; live duplicate-chat acceptance still pending.

2026-11-07 probe metadata follow-up:44 ChatGPT bridge/API tests passed12.44s; JavaScript syntax passed. Actual IAB screenshot play-existing-bootstrap-draft.png shows retained bootstrap-looking draft, not successful delivery. No draft altered. Live recovery acceptance remains open.

2026-11-07 draft provenance fixtures:34 passed6.54s. Exact complete local outbound draft resolves source chat/message/status; prefix, human message and modified text rejected. Read-only lookup, no browser mutation. Live draft ownership has not yet been queried with updated QA imports.

2026-11-07 actual IAB provenance probe: authenticated homepage draft blocks send; no generation active; exact local outbound match absent (draft_source null). Screenshot play-draft-probe.png. This refutes treating the observed prefix as sufficient ownership evidence. No clear/resend; live PLAY recovery still incomplete. QA API26856/18984.

2026-11-07 reversible draft service:19 draft/API fixtures passed7.74s; JS syntax passed. Fixture archives Hebrew text, restores it, prevents overwriting a current draft and retains saved copy. No live recovery or public MCP claim.


## PLAY draft recovery — 2026-11-07

Two draft fixtures passed (0.65s); app.js syntax passed. In isolated IAB UI on port 18984, archived 23,342 characters before clearing; the initial fill selected but did not erase text. Targeted unchanged-draft fallback then verified empty composer. Restoration retained all text but added six newline characters (two runs of three), so exact verification correctly failed. Archived restored content and verified clearing again. Original copies retained. Production untouched; full PLAY task roundtrip remains pending.

Live new-conversation PLAY after recovery: IAB confirmed listening and durable final conversation URL ending 593247d2331b after reload (temporary local-chatgpt URL resolved). Screenshot: E:/AI/audits/browser-chrome-20261107/play-linked-final-url.png. Stale probe warning is hidden while listening. Full task execution roundtrip still pending.

## Idle PLAY browser access — 2026-11-07
21 focused browser-access/draft/API tests passed in8.29s. Real IAB isolated18984: refreshed frame, selected connected tab, clicked composer, typed and sent a read-only browser_tabs request while PLAY remained enabled. Local transcript confirms user request at12:54:09. Browser pane hidden during processing. Task/result acceptance pending.

PLAY live acceptance exposed an absent initial cursor in empty conversations. Fixed bootstrap receipt anchoring and old-session fallback.28 bridge/access tests passed5.52s, including existing missing-cursor anti-replay regression. Previously consumed action was not replayed; submitted a new read-only request through IAB for live verification.

After cursor fix, a fresh user request was recognized and queued while pane hidden. ChatGPT instead used its installed MCP connector and reported Local Agent unavailable; isolated QA database correctly contains no task for that remote call. PLAY protocol v2 clarifies route ownership.1 protocol test passed0.25s. Revised live roundtrip remains pending; no complete acceptance claimed. Screenshot E:/AI/audits/browser-chrome-20261107/play-transport-collision.png.

## PLAY signed-in acceptance and repairs — 2026-11-07
Live protocol v2 acknowledgment succeeded in the existing conversation. Actual task 9c16c33407eb4243b40acfc9c6ee0b41 failed before tools due catalog context overflow. After desktop catalog reduction, task 373ad553ef3443708054c4946e105032 called browser_tabs three times and observed seven tabs, but its completion gate misread a prohibition as a close request. No close action occurred. Fixed negation and proposal handling. Transport recovery also needed generic-error receipt reconciliation and consumed-reply idle restoration. 34 core/context tests passed16.87s; 39 close/bridge tests passed7.59s; subsequent32 bridge tests passed7.89s. Full332 tests passed89.00s before the last recovery changes. Production and public MCP remain unchanged. Real successful end-to-end result delivery still pending.

Full335 tests passed102.49s before the keyboard-submit adjustment. Task cb7d881aca6648ab8fca4558b5f5f04a returned seven tabs after one browser_tabs call, but automatic feedback remained a draft and delivery was correctly uncertain. Existing draft submitted once through observed IAB UI for recovery; this is not automatic end-to-end acceptance. New keyboard-submit adapter:32 bridge tests passed7.70s.

Automatic PLAY result delivery verified: task708dccf24c7c49d2819ade085bb2a339 ran browser_tabs once, returned7, and persisted chatgpt_delivery sent=true with new message4937b254-a6c8-44b8-a49d-8c1af105605b. Independent IAB inspection of the linked conversation confirmed automatic result and ChatGPT answer7; no manual send for this task. Task execution4.17s. Evidence E:/AI/audits/browser-chrome-20261107/play-automatic-result.json and .png. Local listener remained waiting_reply despite remote answer; added safe idle refresh for waiting_reply and frame-only viewing (35 tests passed8.44s), recovery verification pending. This proves this read-only task roundtrip, not all PLAY/memory requirements.

2026-11-07: Grouped-message PLAY mapping live-verified on isolated API18984/PID23880. Task708dccf24c7c49d2819ade085bb2a339 automatically delivered result7; after mapping fix runtime last_reply=7, phase=listening, error empty; IAB tab12 showed the same answer and listening badge. Evidence: E:/AI/audits/browser-chrome-20261107/play-automatic-result.json. No manual result send for this task. Earlier manually recovered task is not counted. Latest focused tests35passed7.79s; full regression session90336 running. Native Hub implementation, no APC port.

2026-11-07: Live task ef3e9200def345ca8890fe740bd23c50 read source result7 and invoked conversation_memory_review. Browser ChatGPT returned correlated review458e2235220847a3b9c7d50f26280530, confirmed with accessible historical evidence in12.90s. Subsequent local answer-review distorted the feedback; this is NOT complete task acceptance. Saved memory-live-result-b.json. Added deterministic memory-only feedback reporting and explicit assistant-report source retention;28 focused tests passed8.35s. Earlier full337 passed91.63s predates these changes.

Live retry37f186b1db8d476f81e1489b0f86acc6 retrieved the correct saved browser review but final validation failed because saved-review evidence was omitted from the reviewer packet. Fixed evidence retention and added history/order regressions;30passed4.66s. New isolated Engine task a2d0ccfbe7ab4998b8d8a3483fe20176 running against API18984 PID22516/session28760.

2026-11-07 real Engine acceptance d: a2d0ccfbe7ab4998b8d8a3483fe20176 completed execution in24.84s (waiting_review). Exactly conversation_history then conversation_memory_review; final text preserves confirmed feedback, exact source7 and remote evidence, explicitly disclaims current-machine verification. This reused the correlated saved browser response from the earlier live consultation, not a second remote send. IAB displayed the same final text and listening status; evidence memory-live-result-d.json and memory-feedback-success.png. Production unchanged; arbitrary recall and public MCP acceptance remain unproven.

Full current regression:345 tests passed88.66s, session60964 exit0. Includes latest feedback/history report fixes; real acceptance scope remains the isolated scenarios above.

## Project binding / PLAY continuation acceptance — 2026-11-07

Full regression after the final code changes: `python -m pytest -q`: **352 passed in 96.25 seconds**. Tests include same-chat candidate continuation, cross-chat rejection, desktop/API parity, exact file paging, manifest compaction and feedback receipt reconciliation. This is regression evidence, not full product QA.

Real agent task `5f50adce769d45a5b675d1486fa11080` used read_file, tools_enable and project_bind, preserving the chat and changing future workspace to local-agent-hub. Task `7d9a370c25bf4495a37f70a15f4d4af7` used candidate_create and created isolated candidate `27873bf626e64134b65416ad48c11a1d` (233 files). Subsequent failed tasks exposed context-size and cross-task ownership issues; these were fixed rather than counted as successes. Live continuation task `519a0e529fb44622982e250c38872df2` has been observed running via actual MCP `get_task`, with successful candidate_inspect actions. Final outcome is recorded in `E:/AI/audits/browser-chrome-20261107/resumed-task-mcp.json`.

IAB verified the enabled project selector and persisted project selection. Evidence: `project-binding-interface.png` in that audit directory. Actual MCP call_tool forwarded to HTTP on port18984 and candidate_inspect returned HTTP200. The externally connected public MCP still points to a different instance; public deployment/parity is not claimed. No production activation, commit or release was performed.

Follow-up: the live 4B run initially repeated tool enabling/inspection because only its latest tool group fit inference input. A bounded factual ledger of successful tool names now survives context compaction without changing the original objective or durable history; candidate Git detail is summarized separately. After reloading and resuming the same task, actual candidate_read and paginated read_file calls completed and task519a0e529fb44622982e250c38872df2 reached waiting_review. This verifies resumed execution, not the correctness of every claim in its generated summary or completion of the entire development plan. PLAY result evidence now also includes candidate/project/context tool results.

### Supervised code execution — 2026-11-07
The shared PLAY/MCP director contract now assigns map retrieval, task decomposition and evidence review to the supervising model. It requests focused indexed sources/related tests and delegates candidate repairs to the configured coding model. New MCP `coding_model_settings` reads/changes the same persisted coding model as the UI without replacing the general/vision model. In the audit instance the previous coding_model was empty; it is now saved and read back through MCP as `qwen2.5-coder:7b`. This confirms configuration, not yet a completed Coder repair. Candidate/project/context actions are included in PLAY feedback. Resuming an existing handoff restores its authorized objective if pause handling had cleared it.

Regression run after context/progress fixes: 353 passed in92.35s. Subsequent supervision changes:52 focused tests passed, one protocol ordering assertion failed and was fixed by retaining the original transport rule first; the protocol/API rerun passed3 tests. Final combined verification follows. Public MCP deployment remains unverified.

Final checkpoint for this repair: full suite353 passed in96.35s; after the last catalog-focus change,8 binding/protocol tests passed in4.26s. Desktop-dispatched coding now exposes the development catalog without unrelated UI schemas; explicitly enabling desktop/browser groups restores those tools. Live resumed task c6d725a36a134b708a3e8dd1e6528f9f observed missing index, ran context_refresh (234 indexed files), and then context_search returned source references. Evidence: E:/AI/audits/browser-chrome-20261107/map-resumed-mcp.json. This is actual local agent execution observed through the local MCP facade, not a claim that the entire delegated development task or public connector deployment is finished.

### 2026-11-07 PLAY preparation recovery
- `pytest tests/test_chatgpt_bridge.py tests/test_project_binding.py -q`: 44 passed in 9.58s. Includes preparation-only recovery and rejection of changed/partial drafts and post-submit retry.
- Live isolated instance 18984: completed mapping task c6d725a36a134b708a3e8dd1e6528f9f feedback appeared in linked ChatGPT conversation; bridge advanced to waiting_reply/submission_started. Director continuation still under observation. Public MCP deployment not updated by this check.

- Linked ChatGPT reviewed the mapping, rejected unsupported local-model claims, and emitted step 009. Real local MCP then returned task 07961d751a55479385f8351c77144086 running with completed project_index_status/context_search actions. Evidence: E:/AI/audits/browser-chrome-20261107/play-continuation-mcp.json and play-feedback-recovered.png. This proves continuation, not completion of candidate repair or the full development plan.

- Full regression suite after PLAY recovery changes: 357 passed in 92.10s. This is automated regression coverage, separate from the live continuation evidence above.

### 2026-11-07 failure feedback and lookup continuity
11 model-context tests passed in0.12s.40 bridge tests passed in9.10s, including failed/waiting_user/waiting_desktop feedback retaining the original objective. Prepared an independent URL-validation acceptance test in isolated candidate27873bf626e64134b65416ad48c11a1d revision1; source unchanged. Asked linked ChatGPT director to run it through the agent, then direct Qwen2.5-Coder repair with read-only tests. This is acceptance preparation, not completed model repair.

2026-11-07 supervised self-repair follow-up: full suite initially 360 passed / 1 failed (legacy missing action_id). Fixed fallback and updated recovery test to assert actionable feedback and no uncertain-action replay; 45 focused passed17.71s; full361 passed93.88s. Subsequent resource warm-handoff regression:4 passed1.26s. Real PLAY step010 ran four failing URL tests; director issued step011 candidate_repair using qwen2.5-coder:7b. It failed before edits because primary warm model was unregistered. Error returned automatically; director issued diagnostic steps012/013. Audit runtime restarted with fixes, explicit primary load verified. No completed source repair or public MCP deployment asserted yet.

Further validation:363 full tests passed100.72s before the final no-op/director-yield changes;31 focused engine/worker tests then passed20.75s. Real Qwen2.5-Coder loaded alone (5.47GB VRAM), produced unchanged source twice; revisions2/3 failed4 and passed8. These are explicitly failed attempts, not successful repairs. Original acceptance test unchanged. Added no-op rejection and immediate director return; runtime PID23964 loads these fixes.


### 2026-11-07: observed ChatGPT/Qwen self-repair acceptance
Real Web PLAY step 014 used Qwen2.5-Coder 7B to fix BridgeTranscript.link URL validation in isolated candidate revision 4. Model time 44.33s; acceptance and existing tests: 12 passed in 2.44s. Independent hash checks confirmed protected tests unchanged. ChatGPT received actual diff/results, requested read-only review step 015, then accepted the isolated repair for Codex integration review. Evidence: E:/AI/audits/play-ui-20261107/self-repair-acceptance.json and director-review-complete.png.
Codex integrated only the hash-verified source change and independent acceptance fixture into shared source. No production deployment or public MCP parity is claimed. Earlier full suite: 366 passed in 94.48s; post-integration full regression is being recorded separately.
Fixed global evidence compaction: diff changed-file counts and bounded path summaries survive omitted patch bodies; omitted changes no longer appear as an empty files list. Focused model-context regressions: 12 passed in 0.11s. These are native Hub fixes, not copied APC components.
Remaining: production activation, public MCP end-to-end parity, full Guardian upgrade/rollback acceptance and broader implementation-plan/UI QA. The full plan is not complete.

Post-integration regression: 371 passed in97.03s. Director review step015 actually called tools_enable, candidate_inspect and candidate_diff; it accepted the previously recorded 12-test repair result, but did NOT run a separate candidate_test/candidate_read. Do not describe it as a second independent test run. Codex subsequently ran the full shared-source suite.

2026-11-07 Git acceptance (in progress): user authorized MellowYAK/MellowCodex publication and subsequent validated-change commits. Agent preflight initially repeated filtered empty ls-remote output; paused that read-only task, supplied precise director guidance, and a second agent task observed REMOTE_EXIT=0 REF_COUNT=0 with credential.helper=manager. Global shell evidence guidance now recognizes legitimate empty listings and asks for one explicit count/exit check instead of repeated filters. Publication rules added to AGENTS.md; .gitignore excludes runtime secrets/databases/profiles/artifacts. No push success asserted at this checkpoint.


### Git publication and runtime recovery — 2026-11-07
Agent task d013a2a334d343718be75384e29ef44e performed the initial commit and push to https://github.com/MellowYAK/MellowCodex, branch main, commit b535fb37f8d3181914d3142e7de6993cdf8779f7. Its command output confirms matching local/remote HEAD and clean status. Codex reviewed 239 staged blobs (1,714,965 bytes) before publication; no scanned credential patterns, sensitive extensions or oversized files were found. This was supervised execution with explicit director commands, not an unsupervised Git benchmark.
Audit runtime 18984 restarted as PID23984 with current evidence-compaction/shell-guidance fixes. PLAY restored connected/listening with no pending outbound replay. Agent task af144d8db2d343278a4afb6f4a24771f then executed project_git_status and one run_shell status check, correctly interpreted empty output as clean and completed without the earlier loop. 14 focused Git/model-context regressions passed in2.84s after the shell guidance edit. Production/public MCP services were not restarted or upgraded.
Native Hub changes; no APC code imported in this checkpoint. The wider technical plan, public connector parity, full Guardian deployment/rollback acceptance and UI QA remain incomplete. Future completed validated changes are to be committed/pushed by the agent under AGENTS.md publication rules.


2026-11-07 public MCP Git acceptance: task 6d06fb7c5f94424e9cd7194a78f39178 executed run_shell through the public connector and returned equal local/remote main hashes b618f0699ec6fc1bc01e7f300bb8f6ae083e7e1b, exit 0, clean status. This verifies actual public-MCP Git read access. Initial attempt in an older conversation was rejected before execution with HTTP409 because an unrelated prior action remained uncertain; that history was preserved. The read-only Git test used a separate persistent Git conversation. This does not establish discovery of all new development/memory tools or autonomous repair/deployment parity.


## 2026-11-07 — source-first versus APC baseline (development, not released)

Independent Git/AST reference for Ember Video: 774 tracked files, 310 eligible text/source files, 215 Python files and 1,689 Python function/class declarations. Fast index after removing the 1 MB source exclusion: 310 files, no missing/extra paths and no hash differences. Existing syntax error in ember_video/install_qwen.py is retained as syntax_error, not represented as successful parsing. Evidence: E:/AI/audits/ember-map-comparison-20261107/fast-comparison-no-size-exclusion.json.

IAB at isolated port 18985 verified selecting Fast source exploration, persisted selection after reload, searching render_storyboard and opening the real gateway.py source. This exposed a stale map after refresh, subsequently fixed. MCP registration/HTTP fixture validates both mode changes and readback; this is not proof that the public connector is deployed.

Live Qwen3.5:4b Engine trials 01–03 timed out at 150–180 seconds without a final plan; trials 04–05 were stopped after 54/47 source actions without convergence. All remain in E:/AI/audits/ember-fast-20261107/acceptance*.json. No Ember application changes, downloads or media jobs were authorized or performed. Passing index equality is not passing autonomous project understanding. Trial 06 returned a plan in 224.70 seconds, but independent review rejected inaccurate API/worker claims. Trial 07 stopped after 131.82 seconds following three malformed source-handle calls; its intermediate model summary also inferred absence from unread source. Replaced inferred checkpoints with recorded excerpts and added exact indexed-path reads. Trial 08 is in progress; no autonomous parity claim.

Regression: 377 tests passed in 101.55 seconds before the large-source and final focused-packet changes; subsequent context/index/MCP/model-context focused set passed 33 tests in 10.62 seconds. A >4 MB streaming/tail/dedup test also passed. Further verification and agent acceptance remain in progress. New fast workflow is native Hub implementation; it imports no additional APC code.

Trial 08 failed at 27.03 seconds because added source evidence exhausted the inference packet; bounded the supplementary excerpt packet and launched trial 09. Full suite at this checkpoint: 384 passed in 107.43 seconds; subsequent path/cursor focused checks: 21 passed in 10.04 seconds. Public services remain unchanged.

Trial 09 ended incomplete at 238.80 seconds: the model used the intuitive path argument while the older running schema still required ref. The shared local/HTTP/MCP schema now accepts exactly one of ref or path, verified by the registration-to-HTTP fixture. Trial 10 runs the corrected schema and source continuation logic. 26 focused checks passed in 7.07 seconds after those changes.

Trial 10 exposed a controller KeyError after 62.43 seconds when continuing a path-based read. Normalized path/ref identity using actual returned references and added a path-based continuation regression; trial 11 follows. This failure is not an indexing coverage failure and is not marked successful.

Trial 11 was stopped after observing a pagination cycle: the continuation controller considered only the latest matching page. A regression now verifies interval union across earlier pages, including path-based reads. Its isolated model context changed from 16K to 32K during the run, so it is not a fixed-setting timing benchmark. Trial 12 uses 32K from the start; observed GPU allocation was approximately 5.7 GiB out of 8 GiB with one local model. Full suite before the final prompt-prefix/search edits: 388 passed in 103.00 seconds. Subsequent focused source/search checks: 16 passed in 7.41 seconds; model-context checks: 15 passed in 0.14 seconds. Agent understanding acceptance remains pending.

Trial 12 ended incomplete after 337.49 seconds following a read-only shell timeout. It exposed a separate 300 KB generic read_file cap; generic text reads now stream bounded character pages without that file-size exclusion. The local answer review now receives full selected source ranges rather than shortened text labelled as a complete range. Trial 13 returned an empty draft after 34.73 seconds; mutable evidence at an assistant-prefill position was corrected to a clearly labelled runtime user message, and empty answers are rejected without another model review call. Trial 14 was stopped after observed source-lookup drift; filename and distinctive measured AST symbol queries now prioritize their actual source definitions over incidental localized mentions. These are native Hub changes, not additional APC imports.

Checkpoint verification: 392 tests passed in 102.27 seconds before the final empty-response and search-ranking edits; 32 focused tests passed in 7.33 seconds after the empty-response fix, and 19 context-mode tests passed in 8.17 seconds after filename/symbol ranking. Trial 15 is a fresh read-only actual Engine run with Qwen3.5:4b, 32K context and no GPT feedback. Its outcome is not yet accepted; production/public MCP has not been restarted or deployed with these changes.

Subsequent full regression: 394 passed in 104.72 seconds. Named-function cursor regression initially exposed a padding mismatch (3 versus the established 5 lines), corrected; 20 focused tests passed in 8.66 seconds. This does not validate the pending actual agent investigation. Its repeated broad lookups exposed incidental-source drift; a separate regression now covers tracing the strongest already-read implementation before unrelated matches.

Trials 15/16 were stopped and recorded as unaccepted after observable lookup drift (unrelated voice implementation and diagnostics/relay source respectively). Added component-aware lookup for guessed compound identifiers, with an explicit heuristic notice; observed Ember lookup now returns image/video implementation and tests instead of diagnostics. 22 context-mode regressions passed in 9.79 seconds; 15 model-context tests passed in 0.10 seconds. Trial 17 runs the updated workflow against the unchanged original task; no per-project file list or expected plan is injected.

Full regression at that checkpoint: 397 passed in 111.82 seconds. Trial 17 exposed missing from-package module relationships and a draft falsely assuming native text-only video support; local consistency review rejected that draft. Fast extractor now records from-import module candidates and prioritizes concrete modules over package markers, with unchanged baseline bytes verified in a regression. 23 context-mode tests passed in 10.51 seconds. This is a fix to source relationships, not a claim of full cross-language semantic analysis or successful final agent acceptance.

Trial 17 stopped unaccepted after 300.57 seconds. Trial 18 used installed Qwen2.5-Coder 7B at 32K context, automatically replacing the managed 4B model; Ollama reported only the coding model resident. It returned an unverified plan after 127.84 seconds without source-tool calls beyond startup instructions. Added a model-selected-concept/source-grounding startup phase using the same runner and action log. 29 focused mode/integration checks passed in 13.11 seconds; 44 indexing/inventory/integration/mode checks had passed in 18.20 seconds before this startup addition. Trial 19 tests the new startup with the same original read-only task and coding model. No GPT feedback, Ember edits, public deployment or successful parity claim.

Trial 19 returned unverified after 146.62 seconds: its search concepts selected voice-related sources instead of the image/video implementation. This is a failed understanding acceptance, despite actual search/read/related actions. Trial 20 returns to Qwen3.5:4b with the same new source-grounding startup. Model selection changes remain confined to the isolated audit state; production settings are unchanged. Current-window screenshot requested by the user was captured separately; its existing PLAY page load error is not the transport used by these local Engine trials.

Trial 20 was stopped unaccepted after broad concept searches prioritized generic documentation. Fast search now removes generic query boilerplate when distinctive terms exist and ranks matching implementation basenames without excluding other matches. 25 context-mode checks passed in 11.21 seconds; full regression subsequently passed 400 tests in 112.59 seconds (regression-latest.txt). Trial 21 is a fresh actual Engine run with the unchanged read-only task: it reached text/image and image/video implementations, UI, validators and tests, but its first draft incorrectly claimed complete text-only video support. The local reviewer rejected the draft but supplied misleading secondary objections based on partial excerpts. Added general input/output-contract comparison guidance and focused review priorities after that observation; these final prompt changes are not included in trial 21's already-loaded code. No independent understanding acceptance, public deployment or publication is claimed.

Trial 21 subsequently repeated a literal decorator lookup using bag-of-words results. Added exact call/decorator matching before token fallback in Fast only. 26 focused context-mode tests passed in 11.83 seconds; direct adapter lookup of the observed decorator found ember_video/image_video.py at line 162. This proves source navigation behavior, not the model's final interpretation. git diff --check passed (existing line-ending warning only).

Trial 21 reached the audit's 600-second deadline (600.10 seconds) without a valid final answer and was cancelled by the harness. It is an unsuccessful understanding test, retained in acceptance-21.json. Full regression after contract guidance and literal lookup: 401 passed in 110.67 seconds. Trial 22 uses installed Qwen2.5-Coder 7B with the same task and updated shared workflow, confined to the isolated audit settings. Results remain pending.

Trial 22 returned after 61.86 seconds, but independent review rejected its vague/incorrect attribution of conversion implementation to frontend JavaScript. A strict all-term search had excluded strong implementation-filename leads when an additional descriptive term appeared. Corrected that filtering and reserved startup reads for later concepts; 27 focused tests passed in 11.90 seconds. Trial 23 reached improved source results, but ended unverified after 122.75 seconds. Its local reviewer incorrectly treated text_image_service.py as nonexistent because it was absent from the selected excerpts; the file does exist in the project. This is a remaining review-grounding defect, not evidence of a missing source file. Neither trial establishes Codex-level project understanding. No Ember source changes, production rollout or Git publication occurred in this checkpoint.

Added agent-owned draft reference grounding through logged context_search/context_expand calls, basename-aware review selection and an explicit observed-file inventory. Trial 24 (75.28 seconds) actually found/read text_image_service.py, fixing the earlier absence error, but independent QA still rejected its conflation of text/image and video capabilities despite local reviewer approval. Added same-directory cross-extension companion candidates (hyphen/underscore normalized), marked filename_heuristic, and frontend-to-companion reads before final review. 29 focused checks passed in 12.44 seconds; an additional real-dispatch fixture verifies frontend and backend source reads and no repeat reads (1 passed in 2.16 seconds). These are native fast-mode changes; APC baseline remains separate. Fresh actual acceptance and full regression remain pending.

Full suite at the reference-grounding checkpoint: 404 passed in 115.89 seconds. A separate targeted inference diagnostic with API/worker source recognized the mandatory source asset with thinking disabled (26.37 seconds); thinking enabled was slower (78.69 seconds), truncated at 4096 tokens and included an incorrect validator statement. No production reasoning setting was changed; this diagnostic is not agent acceptance. Trial 25 exposed deterministic recursive graph drift: repeated searches consumed the latest dependency list rather than original search results. Stopped only its owned audit processes and recorded cancelled status after 254.88 seconds. Corrected root anchoring/prefix coverage and withholding rejected drafts from future inference while retaining the complete model-event log. 59 focused context/core tests passed in 31.27 seconds. Trial 26 uses the same original task with Qwen3.5:4b and these corrections; not yet accepted.
# Resource-aware development checkpoint — 2026-11-07

61 context/core fixture checks passed in 34.18 seconds, including two external-controller pause/cancel cases. Expanded filename-ranking regression passed separately in 1.74 seconds. Direct Ember index query `text-to-video worker process` now ranks `ember_video/image_video_worker.py` first; this is adapter evidence only. Actual trial 26 was already running older ranking code and remains unaccepted. Only Qwen3.5:4b was loaded in Ollama (4,109,379,828 VRAM bytes); no 7B model was resident. GPU total usage was 5,742/8,192 MiB and 100% utilization during inference. Further acceptance uses the smaller installed model; no concurrent heavy model loading.

Full regression after filename ranking and external task-control guards: 408 passed in 111.62 seconds. After passing observed project context into source-navigation planning: 31 context-mode checks passed in 13.40 seconds. Trial 26 was stopped and recorded as unaccepted to avoid continued GPU use on superseded ranking; unloading was observed with an empty Ollama model list, GPU 1,049/8,192 MiB and 0% utilization. Trial 27 uses the new ranking but predates the navigation-planning context fix; still pending independent acceptance. No public deployment or parity claim.

Hash reuse validation: 40 project-context/context-mode tests passed in 16.90 seconds. Actual Ember repeat refresh indexed 310 unchanged files with zero extraction calls in 0.5309 seconds; evidence hash-cache-verification.json in the fast audit folder. Trial 27 was cancelled through a separate Engine controller and exited cleanly after inference (226.32 seconds), verifying persisted cancellation instead of overwriting it. Trial 28 (234.65 seconds) remained trapped in conversation-history lookups and was cancelled, not accepted. Fresh-conversation evidence framing is being corrected; no successful independent understanding claim.

After hash reuse and fresh-chat framing, full regression passed: 411 tests in 113.28 seconds. Trial 29 stopped at 305.42 seconds without a final answer; it no longer called conversation_history but still repeated broad source discovery. Added explicit read-only draft synthesis with source-grounding/review retained; 63 context/core checks passed in 34.37 seconds. Trial 30 is the actual Engine test of this workflow, still using Qwen3.5:4b without GPT feedback. The classification does not authorize mutations or bypass review.

2026-11-07 incremental-cache follow-up: 42 context/mode tests passed in 18.15 seconds. Added an explicit same-size, preserved-timestamp content edit regression; the cache regression passed in 1.56 seconds. Ember refresh evidence (`hash-cache-verification.json`, audit-only) recorded 310 unchanged files, zero changed/deleted/skipped files, no parser calls and 0.530872 seconds. This is direct adapter evidence; actual Engine search results also report snapshot revision 29 with 310 unchanged files. Full source-understanding acceptance remains separate and unaccepted. Trial 31 produced drafts with unsupported storage/API assumptions and returned to broad search after named-source grounding. Added immediate read-only draft revision after grounding/review, retaining observed sources and treating critic feedback as derived rather than authoritative. No implementation request is converted to read-only synthesis.

Trial 32 completed in 150.83 seconds with waiting_review, not accepted: the same local model still made unsupported project-wide absence/capability claims. Its focused draft revision reduced broad-search loops but temporarily removed source tools from the revision pass, preventing a needed lookup. Source-only tools now remain available during that pass (project map/search/read/relationships); a runner regression verified that a rejected draft can request a missing source and then correct the answer. One focused regression passed in 2.11 seconds. Trial 33 tests this with the same original objective, 4B model and no GPT feedback. These remain native Hub changes, with no new APC code imports or production deployment.

2026-11-07 native fast follow-up: 34 context-mode checks passed in 14.73s after fixing navigation-tree budget pressure on the last source excerpt. Trial 33 failed with context overflow (119.96s); tool-schema and nested-message representation are now budgeted. Trial 34 was cancelled after unsupported source-plan assumptions; it did not include the new filename tree. Trial 35 tests that tree with the unchanged read-only objective, Qwen3.5:4b, and no external GPT feedback. These are not acceptance successes.

Native fast follow-up: 100 context/core/memory/model tests passed in 65.36s; after retaining the prior unverified draft for targeted correction, 67 context/core tests passed in 37.50s. Trial 35 remained waiting_review after 145.87s; incorrect text-only worker assumptions were not accepted. IAB UI on isolated port18985 verified fast/APC selector separation, localized count summary, 310 cached files and zero changed/deleted/skipped after refresh. Found refresh summary did not update until reopening; refresh now waits for queued completion before rendering the new overview. Production not restarted.

IAB refresh correction verified: clicking Refresh updates the timestamp in the open map (17:24:50 to 17:25:49), retaining 310 cached files, without closing/reopening the dialog.

Full regression: 416 passed in 116.16s, before the final source-contract prompt refinement. Trial36: waiting_review,151.60s; worker input assumptions remained unsupported. This is a model reasoning failure, not an index coverage success. Subsequent prompts require the requested inputs to come from the user objective and require a source-grounded transformation for additional component inputs. No Ember files edited, no GPT feedback used, no 7B model loaded.

Trial37: waiting_review125.36s; trial38: waiting_review145.64s. Neither establishes semantic acceptance. Trial39 diagnostic used the same Engine/Qwen3.5:4b with thinking enabled and8192 output budget; cancelled after194.19s of repeated discovery, settings restored by finally. It did not establish a reasoning-mode benefit. Focused continuation fix subsequently passed67 tests in38.03s. An intermediate missing parenthesis was caught by tests, corrected, and the failing run stopped; passing result is the corrected run. Trial40 exercises the focused source-tool continuation without external feedback or diagnostic thinking override.

Final focused-continuation regression:416 passed in151.28s. Trial40 remained waiting_review after126.68s. Independent inspection also found wrong T2I quality value and missing required request fields; the local reviewer itself made an incorrect claim about prompt validation, so its critique is not independent truth. Trial41 is a diagnostic of thinking mode plus focused continuation, not a production setting change. No publication or production restart.

Trial41 diagnostic cancelled after251.58s of repeated equivalent discovery queries; no accepted plan. Temporary thinking/output settings restored, and Qwen3.5:4b unloaded afterward; Ollama reported no loaded models. Awaiting user preference on a short7B comparison versus retaining4B-only. Native index/mapping fixtures and UI checks are passing, but model semantic acceptance and release remain incomplete.

2026-11-07 user-authorized single7B comparison (trial42): actual Engine, Qwen2.5-Coder7B Q4_K_M, same objective/index/context32768/output2048, no GPT. Completed in80.98s, waiting_review,14 actions,9 distinct source files read. Independent review FAILED: the runner did not inspect existing image_video.py/image_video_worker.py/gateway.py before claiming there was no video-generation API; plan remained generic. This comparison does not establish a benefit from model size alone. Original audit settings restored; model unloaded immediately in finally; Ollama loaded_models=[] verified. Evidence: E:/AI/audits/ember-fast-20261107/acceptance-42.json and coder-comparison-independent-review.json. No Ember changes or production deployment.

### 2026-11-07 — component-first navigation
- Confirmed Ollama had no loaded models before implementation. Added a generic regression rejecting invented paths, deduplicating component selections and tracing every selected component. Focused context suite: 36 passed in 38.07s.
- Real local-only 4B task a11a81c1739640728119d870ad32c200 is being evaluated separately; no acceptance claim from fixture success.

- Additional source-contract fixtures: 3 passed in 0.07s, including conditional validators whose fields appear optional. Source snippets are retained without executing project code. Trial 43 ended waiting_review after 181.32s; independent inspection found incorrect image source_id usage and unsupported installation/queue claims despite improved component discovery. Not accepted.

- Full regression run before the final conditional-validator fixture: 419 passed in 115.84s. Trial 44: waiting_review, 176.14s; independently rejected for wrong image identifier and unverified model/worker recommendations. Evidence: component-investigation-review.json in the isolated audit folder. Trial 45 exercises the final validator-inclusive packets, with automatic model unloading in finally.

- Latest context/schema suite: 40 passed in 15.35s. Includes shared-dispatch schema evidence and fast database isolation. This is fixture/API validation, not a live public MCP or UI acceptance test.

- Trial 45 (a37bce1da1274cf9bfe0aafd3721dec4): independently rejected after the draft replaced text-only input with a user-supplied image and claimed operational success without execution. Diagnostic cancellation requested to avoid further redundant inference. Static evidence improvements do not establish semantic parity. No production deployment or completed-release claim.

- Trial 45 ended waiting_review after 158.83s; unload verified zero loaded models. Observed late source-review state overwriting cancellation; added a persisted pause/cancel check after review before state transitions. This control fix has targeted regression coverage; a real cancellation retest has not yet been run. Semantic source-understanding acceptance remains failed.

- Final engine core regression suite: 34 passed in 24.70s, including pause/cancel during the final source-review attempt. These tests do not upgrade the failed real source-understanding result.

2026-11-07 feedback continuity: context/engine suite 72 passed in 40.98s; bridge/protocol/guidance suite 46 passed in 9.85s. These are fixtures, not live acceptance. Live IAB ChatGPT sent a new read-only Ember source-contract request, but the listener initially remained idle with request_cursor_missing=true. Added confirmed outbound-ID fallback and restarted only isolated API18984 after verifying no queued/running/verifying tasks. Actual intake/result/review remains under observation.

2026-11-07 live feedback probe: public MCP accepted read-only tasks cf2d8531dcd74aabb8d1f9d3eca11e40, a28d203dbd914a268f92b1a3f11df593, cc6b64e1245249aa8ea3a217bf8e67e1 and b32affdc1ab14c539d90ab32f1ee5301. Real run_shell source evidence returned, and subsequent director correction produced another source read. However the local answer still misidentified consumed_epoch and later answered without a new tool action: semantic acceptance FAILED. Separate probe eb53df46ddfc4ac19c0d499222217432 repeated source reads and was cancelled by the test supervisor. This is not completion of the feedback feature. Public API8876 returned 404 for chat project binding; its runtime remains older than current source. Isolated PLAY18984 restarted (launcher3280) with the continuity fixes but reported waiting for page/login/verification; user asked to identify the visible state. No production upgrade or Git publication. All probe tasks inactive and Ollama models empty after cleanup. Evidence: E:/AI/audits/play-ui-20261107/feedback-mcp-probe-20261107.json.

2026-11-07 PLAY load-error repair: 50 bridge/protocol tests passed in 9.54s, including bounded retries and protection for drafts, pending sends, login, generation, overlays and changed URLs. Isolated API18984 restarted (launcher13208) after confirming no active tasks. Live IAB connection panel instead reported “Open the saved ChatGPT conversation or explicitly select a different tab”; clicking existing-tab selection did not restore the binding. Thus error-page recovery is fixture-tested, not live-verified. Production untouched.

## 2026-11-07 — PLAY original-chat recovery and two-way feedback (0.14.1)

- Automated fixtures: `python -m pytest tests/test_chatgpt_bridge.py tests/test_bridge_transcript.py tests/test_play_protocol.py -q`: **64 passed in 13.14s**. Includes saved bindings, missing/redirected tabs, per-chat cursors, stop/resume, new-chat bootstrap, pending-send preservation and busy inference notification behavior.
- Actual agent acceptance in isolated app 18984, Qwen3.5:4b, Web PLAY: first task `3ed1fa1597e94af694ae74686b4f828e` used project_context and read_file for pyproject.toml only; ChatGPT reviewed its tool evidence and independently issued the second step. Task `ac8fbbe954674f908bb4cea066fef81b` used project_context and read_file for hub/__init__.py only. Both reported 0.14.0 (the source version at test time), no tool errors or writes. ChatGPT's final review confirmed step separation and matching versions. Local task state remained waiting_review; this was not human approval.
- Original local/remote chat association was retained through service restart. Actual UI stop/resume retained chat_id, run_id, seen messages, action IDs, latest/own user IDs and outbound receipt, returned to listening, and did not send a duplicate bootstrap.
- Prior Recovery-02 was a failed scope trial: the model read both files on each step. It is not counted as acceptance; its observed failure led to separating CURRENT STEP from OVERALL HUMAN OBJECTIVE in dispatch.
- Evidence: `E:/AI/audits/play-ui-20261107/recovery-feedback-acceptance.json`, `recovery-continuity-before-restart.json`, `recovery-continuity-after-restart.json`, `recovery-ui-resume-proof.json`, and `recovery-feedback-success.jpg` in the same directory. Private runtime/chat data is not published.
- Limits: no OS reboot, no public MCP deployment/acceptance, no full Ember project understanding acceptance, and no universal browser/model guarantee. Native Hub implementation; no additional APC source copied.


## Recovery implementation resumed — 2026-11-07

User authorized execution of LOCAL_MODEL_RECOVERY_PLAN. Verified pre-edit snapshot: E:/AI/audits/recovery-baseline-20261107-185806 (247 files, ZIP bytes checked against SHA-256 manifest). Preserved pre-existing dirty work.

First native Hub correction: directed tasks no longer have repeated context calls silently replaced by autonomous exploration. Model events now retain done/done_reason and fingerprint/count metadata for prepared packets without storing another source-text copy. No APC source added.

Focused regression: 95 passed in 50.41s before the additional packet-fingerprint telemetry. Real isolated Engine task 99ff41c3914e433e8e5f6fea1b9e50bd took 37.95s and is NOT semantically accepted: it read both target files but ignored requested ranges and incorrectly generalized missing video capabilities from image-only excerpts. All four inference responses ended with done_reason=stop, so this observed failure was not output-length truncation. Prompt counts ranged from 7908 to 9478; prepared-packet telemetry was added after this run and is not claimed as its evidence.

Next: controlled exact-source mini-evaluation, then structured source/range obligations in the existing Guidance and shared dispatch. UI/MCP/PLAY acceptance and publication remain pending. No production restart or deployment performed.
# Recovery continuation — 7 November 2026

- Real GPT review of the worker draft was received in the existing feedback conversation and saved locally as `recovery-directed-20261107/gpt-worker-review.txt`. It rejects the unsupported `ConditioningItem(None)` proposal and distinguishes the observed worker from unverified pipeline capabilities. Codex manually relayed this diagnostic; it is not proof of automatic PLAY recovery.
- Directed prompt separation: 45 context/integration tests passed (18.57s). Real task `3a8f013be34545da929f31dcdd06990d` returned in 26.27s but still incorrectly inferred text-only capability. **Not accepted.**
- Minimal source-only adapter diagnostic: three 4B requests with the same numbered source and no tool catalog, saved in `minimal-worker-probe.json`. All ended with `stop`, not length truncation. Responses contain incorrect or contradictory branch interpretations; this is evidence of a reasoning problem even with a small packet, not a successful benchmark.
- Structured required-read real task `5c13804b287d46c79a2652ef195719be` executed the exact requested worker range. Coverage initially rejected its trailing empty line; that verifier bug was fixed and regression-tested. No semantic success claimed.
- Guidance/context/core checks: 83 passed (41.90s). Bridge/protocol/guidance after fixing a missing test import: 64 passed (13.54s). Trailing-empty-line/protocol checks: 10 passed (1.67s). An earlier run had 1 failure and 136 passes due to that missing import; retained, not counted as a passing run.
- No production restart, deployment, Git publication or Ember source modification is established by these tests. Autonomous and automatic-feedback acceptance gates remain open.

Recovery follow-up evidence (2026-11-07):
- Combined core/context/integration/guidance/bridge/protocol suite: **144 passed in 78.75s**. Per-call inference profile test: **1 passed**, 35 deselected (0.63s). These checks do not certify model understanding.
- Real structured source task `808b829c9c3a4ff3aa786769dbfaccaa`: 27.61s, exact requested worker range after AGENTS bootstrap, no further source exploration. Actual GPT critique was supplied. It corrected the mandatory-image conclusion, but line citations and an unsupported final proposal remain wrong. **Partial improvement, not semantic acceptance.**
- Identical small-packet thinking trial with 1600 output tokens returned no final answer and `done_reason=length` after 30.92s. A separate 4096-token diagnostic returned the correct core answer and matching line citations in 37.69s (`stop`), and a first repeat in 56.66s; the third returned in 46.80s with the correct branch/input conclusion. Its frame-extraction citation names the conditional start (45), not the exact call line (48), so exact citation acceptance is still imperfect. This is one controlled source question, not full runner acceptance; thinking is not enabled globally. The new per-call profile does not mutate persisted model preferences.

- After truncation guard: all 37 core tests passed (26.53s). The corrected coverage checker reports no missing source for task `808b829c9c3a4ff3aa786769dbfaccaa`; its semantic state remains waiting_review.

### Source coordinate recovery checkpoint — 2026-11-07
Read-only synthesis now sends explicit observed line numbers; raw action evidence stays unchanged. When formatting alone would evict the final source range, packet budgeting removes the added line numbers before discarding source. Native Hub change; no new APC code imported.
Validation: initial context-mode suite 1 failed/40 passed exposed the formatting overhead; corrected fallback then 41 passed in 16.08s. Model-context/source-contract/project-context tests: 27 passed in 3.09s. git diff --check passed (CRLF warnings only). No deployment or publication.
Second source diagnostic uses actual indexed image_video.py:31–47, hash 2fdab992e08a6fbf9c99221fcc607a960fb5a378c7a0a9a44c5b06489c01934f. Independent isolated Pydantic oracle tested all 12 kind/identifier combinations, with only three accepted. This is adapter diagnostic evidence, not runner acceptance. Thinking 4096 failed the first two repeats with empty final output and length exhaustion (80.89s/77.06s); third repeat still running at this checkpoint. Do not enable this as a global production default based on earlier worker-only successes.
User added optional GPT-to-local English instruction normalization. Preserve original request and derived instruction in durable provenance; only active-context inclusion expires. Existing context system instructions and translation-catalog default are English; source is not translated. Current failing diagnostic already uses English, so language normalization alone is not proven to resolve reasoning failures. Compare equivalent English/Hebrew requests before choosing policy. Use existing Guidance/PLAY pathways rather than a parallel task service.

Recovery source-contract diagnostic completed — 2026-11-07: all runs were English and without GPT/Git. Thinking4096: two empty length-limited answers, third 57.77s with correct field declaration list but incorrect treatment of project_id and incomplete prompt-only reasoning. Nonthinking4096 three repeats (6.76/7.16/5.72s) falsely made default fields required. Adding measured AST metadata fixed the field list but three repeats still inverted the validator semantics. A decomposed twelve-row truth-table prompt scored [5, 9, 10] out of12, against isolated Pydantic execution. Thus neither global thinking nor English-only rewriting is accepted as the solution. Artifacts: recovery-directed-20261107/contract-*.json; all failures preserved. Model unloaded; no running diagnostic remains. Next: source-bound GPT instruction/correction on this same contract, and autonomous verification/adapter comparison; do not claim automatic feedback or runner acceptance from these diagnostics. Optional translation must use existing Guidance provenance, retaining original input and derived instruction rather than deleting audit history. No new APC imports or deployment.

## 2026-11-07 — independent GPT correction and scoped runner

- Actual GPT browser feedback on the 17-line Generate contract corrected the local model. Three adapter trials matched all 12 independent Pydantic cases (9.55/4.81/4.80 seconds); no expected-case table was supplied to the local model. These are diagnostics, not runner acceptance.
- First Engine trial violated its prose read-only instruction by writing analysis_result.json. Stopped and rejected; preserved the exact hash-verified newly created file in the private audit and removed it from Ember by moving it. No prior-file backup existed.
- After tool-scope enforcement, Engine task 4b1ee9908527462d91f94b6231eeaa2c matched 12/12 cases in 21.34 seconds with only permitted reads. Still waiting_review; JSON format was not obeyed and automatic GPT return/review remains unverified.
- 68 guidance/bridge/PLAY tests passed in 13.93s. Earlier test failures (missing async test plugin and outdated protocol-version assertion) were corrected before this run. No production restart, commit or deployment.

## 2026-11-07 — external director evidence delivery

- Focused autonomous Engine trial b56a2bfe3bcc42888f367bacf7bc33d1 completed in 106.58s as waiting_review/unverified. Three drafts each scored 12/12 against the saved independent Pydantic oracle; all added prose rather than returning only the requested JSON. The first prose misquoted the boolean expression. Local reviewer later rejected correct case rows with self-contradictory explanations, causing unnecessary revisions. This separates successful case extraction from failed format/review completion. No GPT, Git, media jobs, code edits or downloads were used by this task. Actual logs and table-only scoring saved privately. Next change must address unsupported local-review contradictions rather than repeat the same case-generation trial. The whole objective remains incomplete.

- Autonomous recovery diagnostic: measured finite predicate cases enabled Qwen3.5:4b to return 12/12 correct validator combinations in 9.78s, without GPT or an answer table supplied by a director. Expected values were compared with the previously recorded independent Pydantic oracle. This is an adapter result, not whole-project understanding. Runner task 398a6db6e689444da57cadbf37924a6c broadened into 11 source ranges and exhausted output after 90.56s. Exact-path trials 1f73b744e5d246baa46a8d5dc4731b5a and c8055da7aa5e422e876632cf2f068098 exposed oversized derived metadata in the source compactor. Fixed metadata priority and complete-class extraction. Trial 8435b458b274449d99a64c1ef584746d still used general context and entered repeated local review; cancellation requested after two rejected drafts. Added focused autonomous synthesis preserving the exact question and measured source facts. No success inferred from these failed trials; artifacts retained privately. 26 focused source/model-context checks passed in 0.21s and four navigation/synthesis checks passed in 0.61s. No new APC imports, deployment or publication.

- Live public MCP source-review trial: first request incorrectly replaced an absolute source path with sandbox/exploration.py. Director correction restored the exact path, but subsequent broadening caused truncation and unnecessary reads. A five-line extraction then succeeded with one tool action in about seven seconds. The local model's interpretation contradicted itself (initial yes versus later no). Independent director correction through the same MCP chat produced the correct false/None interpretation in 2.16s with zero tools. Four terminal waiting_review tasks and full recorded actions/events are preserved privately in live-mcp-source-correction.json. This proves one live same-chat MCP correction cycle, not autonomous semantic correctness, same-task revision guidance, Web PLAY, or activation of development code. No application code was changed by those MCP tasks.
- Directed paged-source synthesis: three focused tests passed in 0.64s. The regression verifies two chunks from the required SHA256 are combined and an older complete version cannot fill a gap. New behavior is native Hub; APC unchanged.

- Follow-up source-retention fix: 66 bridge/source-feedback/visual-recovery tests passed in 12.58s, including a fixture that corrects an answer without new reads and excludes an obsolete screenshot. Replayed the stored real Engine revision 84: old attempt filter returned zero sources; full history contained 21 unique excerpts, of which seven were delivered and 14 explicitly omitted by the bounded packet. Packet total including metadata/omission manifest: 29,215 UTF-8 bytes. No new inference or external delivery occurred in this replay. Public MCP inventory responded but did not contain the isolated acceptance task; this does not establish deployment. No additional APC reuse.

83 focused source-feedback/guidance/bridge/transcript/PLAY tests passed in 15.71s. Replaying actual Engine action evidence produced two complete source excerpts in 3,439 UTF-8 bytes, including image_video.py 31–47. This verifies packet construction, not public connector deployment. Internal-browser GPT review was requested against the real runner draft and this packet; acceptance of the full automatic loop remains pending.

- Independent GPT review in the existing IAB conversation returned semantic_verdict=supported and format_verdict=needs_correction. Exact response and screenshot were saved in the private audit. This was a Codex-relayed diagnostic, not an automatic PLAY/MCP acceptance. Next action: feed its format correction back into the same runner task via revision-fenced review and verify the resulting JSON, then exercise transport delivery and held-out project scenarios.

- Source-review continuation fix: a source-only director task may return a corrected draft using its recorded source evidence without being forced to execute a fresh action. It remains waiting_review, never semantically approved. This fixes the observed waiting_user result after three redundant synthesis attempts in revision 79. Required-source coverage and other execution-task completion checks remain enforced. Validation: 79 context/core tests passed in 43.56s before this continuation fix; 3 targeted director tests passed in 1.80s afterward. Automatic external feedback transport and autonomous semantic acceptance remain outstanding.

- Actual Engine follow-up revision 84: 21.27s, waiting_review, corrected producer existence/result lookup and prompt-embedding/image-conditioning contradictions. No new source actions were required; same-task existing evidence was reused. This is a directed correction with supplied expected cases, not held-out autonomous reasoning acceptance. Returned actual draft to the existing IAB ChatGPT conversation for independent review; first transmission was incomplete and detected as unavailable, then the complete payload was submitted after verifying composer contents. No duplicate executor task was submitted. Qwen unloaded after testing.

- Independent IAB ChatGPT review of actual revision84 returned supported_with_minor_limitations, 7/7 bounded semantic cases. Minor caveats: distinguish submission endpoint from generation service, explicitly retain unknown underlying image-free model support, and represent consistency separately. Review saved privately as gpt-correction-verdict.json/png. This manually relayed, answer-guided diagnostic does not prove automatic PLAY/MCP operation, generalization, deployment or whole-project autonomous understanding. No active test process remains; Qwen unloaded.


Unreleased — 2026-11-07: local source-review rejections now require exact draft and observed-source quotations before automatic rewriting. Ungrounded criticism preserves the candidate answer in waiting_review with an explicit unverified label and audit event instead of repeating synthesis. Quotation matching does not prove semantic correctness. Native Hub implementation; no APC source reused. Five focused review/control tests passed in 4.79s; live acceptance recorded separately.

Focused source answers with measured input contracts now honor an explicit human request to return a JSON array using the existing model adapter schema option in an answer-only stage. This constrains syntax, not semantic correctness; ordinary requests retain source navigation tools. One focused fixture passed in 0.60s. The preceding unconstrained actual run b359a7d434c3478fbf9079b5194416b0 reached the output limit after 38.38s and is not a pass.

Actual autonomous Engine acceptance 87ef5ae966cc4845ab1b3e7960db4d20: 18.28s, Qwen3.5:4b, no GPT/Git. Complete JSON array, 12/12 unique cases matched the saved independent Pydantic oracle after verifying the current source SHA-256. One local review returned an unsubstantiated rejection; no rewrite loop occurred, draft retained in waiting_review. This verifies the narrow extraction/format/no-loop behavior, NOT general project understanding or external review/deployment. Ollama /api/ps empty after unloading the test model; both stores had zero active tasks. Private evidence: E:/AI/audits/recovery-directed-20261107/grounded-review-score.json.


Unreleased — 2026-11-07: source reviewers may select exact inclusive source line anchors instead of reproducing code. The runtime resolves the quotation only inside delivered source ranges and still requires an exact draft quotation; range coverage does not prove semantic correctness. This avoids losing legitimate criticism because a small model mangles code or newline escaping. One focused review fixture passed (0.61s). Native Hub change, no APC code reused. Broad autonomous trial 6a2be3068e5643b193148bebf04af7b2 failed in 61.27s despite 15 observed source ranges: unsupported model-capability claims and a new backend instead of composing existing producers/consumers. Its local critic identified a real non-image branch error but provided a nonmatching quote. The trial remains a failure, not indexing acceptance.


Unreleased — 2026-11-07: broad source synthesis ranks task-matching implementation ranges ahead of incidental recent reads. Filename overlap is only a retrieval hint; measured contract/flow presence breaks ties. Budget trimming now drops the already-used filename map and duplicate derived contracts before dropping raw source. Source logs retain all ranges. Replaying failed task 6a2be3068e5643b193148bebf04af7b2 previously delivered only text_image.py, text-image.html/js and config.py (11 omitted); the corrected packet retains text_image.py, image_video.py and image_video_worker.py, preserving the producer/consumer/validator sources. This packet replay is not semantic acceptance. Two focused fixtures passed (0.62s). Native Hub changes, no APC source copied.

2026-11-07 follow-up: broad autonomous 225fdd4c5c674af0aaa162d78de8100f took 137.8s and remained semantically incorrect after local review. With source prioritization, 08dfbeb2d76d4461975bf6bdcfc140bf took 35.55s and correctly proposed composing existing producers/consumers, but still misread fields, asynchronous readiness and runtime availability. Neither is acceptance. A manually relayed IAB ChatGPT correction resumed the same task (revision14) in18.44s: core input/readiness understanding improved, but invented underscore routes, a fixed timeout and cleanup behavior remain. Next method separates director-owned synthesis from bounded executor fact extraction; no repeated broad self-review. The revised Engine recorded delivered source manifests in this real run. No Ember changes, deployment or new APC reuse.

Unreleased — 2026-11-07: the shared MCP/PLAY director contract now changes responsibility after a failed semantic correction: director owns synthesis and decisions; executor returns bounded source facts before concrete implementation steps. It explicitly checks route declarations, async readiness, field mapping and evidence for cleanup/retention. This is guidance, not a guarantee that the provider follows it or proof of automatic transport. One focused PLAY protocol test passed (0.23s). Native Hub change, no additional APC source reused.

2026-11-07 same-task revision24: the bounded director fact-extraction step completed in25.14s but FAILED semantic and JSON acceptance. It fixed route prefixes, yet again confused required/defaulted fields, omitted request_id, emitted a Python conditional inside JSON, and misstated some worker/cancel paths. Do not repeat another broad or compact local interpretation of the same source. Next supervised implementation must deliver exact runner-owned source evidence to the director without rewriting it through Qwen; the director then provides concrete execution steps. Existing source_feedback already retains raw text and hashes and is used by both bridge_controller and mcp_gateway; extend that shared path instead of creating a parallel index or transport. Autonomous broad reasoning remains unaccepted. Engine manifests prove revision14 delivered all6 requested ranges; source preservation alone is not semantic correctness. Actual audit files remain under recovery-directed-20261107. No active/queued tasks in QA or production stores at cleanup; Qwen4B unloaded. Public MCP inventory still exposes the older seven-tool surface and no Ember project, so new code is not verified deployed. No services restarted, no commit/push, no additional APC reuse, no Ember changes.

### 2026-11-07 — original source feedback
- 20 focused tests passed in 2.47 s (source feedback, guidance, PLAY protocol).
- Real isolated Engine resumed task 08dfbeb2d76d4461975bf6bdcfc140bf, revision 33, in 2.30 s and returned six requested Ember Video ranges, waiting_review. No model-start events occurred in that guidance epoch.
- After repairing hash extraction from fast references, replayed its recorded source actions and independently compared all six texts and full-file SHA256 against disk: all matched. Ollama /api/ps was empty. Evidence: E:/AI/audits/recovery-directed-20261107/original-source-verification.json. Hash fix replay is not a second runner run.
- Not established: automatic GPT receipt/review, production schema availability, autonomous semantic correctness, full recovery-plan acceptance.

### 2026-11-07 — PLAY source handoff
- 55 existing bridge tests passed in 12.26 s. New regression validates current-only verbatim evidence once, no historical source duplication, and transition to waiting_reply (1 passed in 0.72 s). It initially exposed a KeyError for missing optional total_lines; repaired the compactor, with 16 model-context tests passing in 0.13 s.
- Internal Codex browser successfully reopened the original signed-in feedback conversation. No new diagnostic message sent this segment; browser availability is not proof of automatic feedback execution.

### 2026-11-07 — schema completeness
- 11 source-contract tests passed in 0.17 s, including syntactically valid truncated classes. Actual persisted Ember fast index: text_image.py1–23 is partial; class16–24 is complete and recovers project_id. Evidence: recovery-directed-20261107/schema-completeness-verification.json. This is adapter evidence, not autonomous semantic acceptance.
- Live MCP inventory was rechecked: only seven legacy tools and old sandbox projects are exposed. Latest guidance/exact-patch transport is not currently accessible there. User asked to restart normally because earlier automatic QA restart was policy-rejected. No restart attempted.


### 2026-11-07 — source packet budget correction
- Autonomous runner task `05ded7ec507f46949144771e75834804`: 103.31 seconds, waiting_review; failed semantic acceptance (inferred automatic orchestration from a UI link). Qwen unloaded afterward, Ollama models empty.
- Context suite initially 46 passed / 1 failed: omitted-location hints evicted the final source. Fixed source priority; four targeted budgeting/directed-source tests then passed in 2.32 seconds. This is fixture evidence, not semantic acceptance.
- Live local OpenAPI after user restart exposes GuidanceRequest.evidence_only; public health responds 0.14.1. Connector tool inventory still has only seven tools, so full updated MCP guidance availability remains unverified.

- Task 77b9fbdd30b748ad88aa28661a542a7e terminal waiting_review in 75.06 seconds. Semantic acceptance FAILED: ignored the composition of existing text-to-image and image-to-video and instead proposed unverified image-free dependency behavior. Review also produced unsupported judgments. No further unchanged trial is justified. Need preserve the relevant producer/consumer evidence together and verify independent director control. Session 57993 terminal; Qwen unload requested after termination.

- After the final source/hint priority fix, the complete context-mode suite passed: 47 tests in 17.15 seconds. This supersedes the earlier 46/1 fixture result, not the failed autonomous semantic trial.

- Map audit on Ember Video: 310 eligible files, 310 indexed, all hashes match, complete paginated coverage; 214 valid Python files / 1689 AST symbols matched. install_qwen.py has a pre-existing unterminated string at line 15, remains text-searchable. Other languages have text indexing, not full symbol graphs. Coverage regression: 1 passed in 1.07s. Audit: recovery-directed-20261107/map-coverage-audit.json.
- GPT reviewed actual original source attachment in the existing feedback chat and requested four additional ranges. Same Engine task 08dfbeb2d76d4461975bf6bdcfc140bf revision 40 retrieved all four in 3.86s with evidence_only, no local inference. All returned texts and full hashes matched current files. This was manual relay and is NOT autonomous PLAY/MCP acceptance. Follow-up packet still needs returning to director.
- User clarified map/retrieval is distinct from semantic feature planning. In supervised mode GPT owns file selection and judgments from the beginning; local model implements scoped prose tasks, exact patches use deterministic tools. Autonomous mapping diagnostic d0153d74eda2427198c8c8dd62c76f0e session42780 started before newest coverage metadata edit; do not claim it validates that edit.

### 2026-11-07: Keep read-only mapping within the requested scope

The real autonomous runner task d0153d74eda2427198c8c8dd62c76f0e ended after 129.47 seconds with an unverified draft that proposed integration work despite a mapping-only objective. Shared source instructions incorrectly required change/test planning for every read-only investigation and a capability-contract table for every synthesis. These requirements are now conditional on the actual request; mapping asks for measured coverage, navigation and relationships. No APC code was imported for this fix. The first regression run found a source-budget regression (47 passed, 1 failed); synthesis instructions were shortened instead of weakening the evidence-budget assertion. Task 76966f004c074a3394f3c62207e39c3f is an actual runner diagnostic launched before that final prompt shortening; its outcome is pending. This is not production or semantic acceptance.

### 2026-11-07: Preserve measured index coverage in synthesis

Actual runner task 76966f004c074a3394f3c62207e39c3f returned an unverified draft after 84.59 seconds. It incorrectly called the 310-file index filenames-only and confused omitted packet entries with parser coverage. The synthesis packet discarded overview.coverage; it now carries measured_index (mode, total_files, coverage) separately from the bounded filename tree. This is a native shared Hub fix, not imported APC code. Qwen was unloaded after the trial.

The four exact follow-up ranges from task 08dfbeb2d76d4461975bf6bdcfc140bf revision40 were manually uploaded to the same GPT conversation. GPT read them and returned corrected source-cited defaults, image readiness, video polling and terminal/recovery states; it requested no additional ranges for that architectural proposal. It explicitly excluded runtime and automatic PLAY acceptance. This validates manual director review of raw runner evidence only, not unattended transport or independent local reasoning. Screenshot remains in the private audit directory.
`nCoverage propagation regression: first run had 48 passed/1 fixture error (missing source ref); corrected the fixture to the actual tool schema. Full context modes suite: 49 passed in 16.82s. Actual runner c2e4b6a3c96e463aa71ebb271200b4fb is running with the shortened synthesis instructions and coverage propagation; session11995. No semantic pass claimed.

### 2026-11-07: MCP catalog diagnostic

Importing the current gateway in the isolated QA root and calling its list_tools returned 68 tools, including project_index, project_context, context_search/expand/related, task_guide and task_request_changes. The currently connected MellowCodex connector exposes only seven legacy tools. Its saved chat/project inventory was read successfully. This is a verified catalog discrepancy, not proof of its cause (cached connector schema versus a different/older running gateway remains unresolved). Do not claim supervised MCP acceptance from local registration. Active autonomous task c2e4b6a3c96e463aa71ebb271200b4fb remains under observation via session11995.

### 2026-11-07: Preserve rejected drafts and diagnose gateway catalog

After three local source-review rejections, Engine previously saved its retry placeholder instead of the latest executor answer. This deprived task_answer and external feedback of the actual draft. Engine now retains that draft, records source_review_exhausted with the critic result and verified=false, and returns both under waiting_review. It does not turn critic rejection into success. Engine regression: 1 passed (39 deselected), 1.16s.

Gateway health now reports a fingerprint/count of its public tool input schemas and whether the source-guidance tool set is registered. No project contents, paths, tokens or credentials are exposed. This helps distinguish the loaded gateway catalog from a cached connector catalog. Six remote tests passed in 2.21s after correcting the SDK field name input_schema. This change is not yet loaded in production. No APC code was reused for these fixes.

Actual autonomous task c2e4b6a3c96e463aa71ebb271200b4fb ended waiting_review after 154.19s; semantic acceptance failed. The final critic questioned image/video conditioning but this alone does not establish a source contradiction. Qwen was unloaded after the run. No unchanged rerun was started.

### 2026-11-07: Exact director patch execution
113 focused Engine, guidance, bridge and PLAY protocol tests passed in 47.40s. After adding parser, replay and uncertain-action checks, 15 guidance tests passed in 3.13s. Two Engine fixtures use the real ToolRunner and candidate storage: valid exact code is written unchanged and diff returned; a stale hash leaves the file unchanged and is not retried. Both prohibit model calls and leave the original workspace untouched. These are controlled fixtures, not live GPT/MCP/PLAY acceptance. The initial trial exposed an unnecessary project_context bootstrap; it was removed for exact patch steps. Earlier full core/task_answer regression result: 52 passed in 30.85s. No model was loaded for these tests.

### 2026-11-07: Mapping review scope and latest real trial
Local review now receives measured_index coverage and is told to evaluate the user's actual mapping/navigation request rather than automatically turning it into feature feasibility analysis. One focused regression passed (48 deselected, 0.62s). This is native Hub code, no APC reuse.
Real autonomous Engine run e5ff40b10c0b4d719b78f8142a41f0ac took 91.99s, ending waiting_review, not accepted. It reported the measured 310 files/1689 symbols correctly, but focused on video, omitted requested image/voice coverage, invented hyphenated Python filenames and produced an unsubstantiated local critique. Trace shows 17 read ranges but only 3 delivered in the final synthesis packet. Initial model queries lumped all requested subsystems together and selected panel/gateway/requirements instead of their implementations. This identifies navigation coverage plus packet allocation as the next concrete fault; another unchanged full run is not justified. Qwen was unloaded; api/ps returned models:[].
Runtime check after user reopened the UI: desktop PID 23804 is not elevated; existing Hub/gateway PIDs 5932/18692/18672/5320 are still elevated. Active HTTP GuidanceRequest still lacks exact_patch; gateway health still lacks tool_catalog. The UI restart did not reload these services. Do not claim deployment or connector refresh.

### Full shutdown — implementation verification
- `python -m pytest tests/test_shutdown.py -q`: 2 passed in 0.41s. Fixtures verify ordered stopping/unload/desktop/server exit, idempotent concurrent requests, and unload failure preventing exit. No real services were stopped by these tests. Live desktop, public MCP and actual VRAM release remain unverified.

- Administrator shutdown launcher: desktop shortcut created and its target verified. Read-only `scripts/shutdown_agent.py --inspect` found eight installation/owned service processes; executed=false. Actual elevated shutdown deliberately left for the user who requested to open it. No claim of verified runtime shutdown.

### Director onboarding packet (in progress)
Added project_brief shared by HTTP, local tools and MCP: measured map, original hashed opening sources and optional task search; no local inference or Git dependency. Native Hub addition; no new APC source imported. Two focused tests passed in 1.30s. Real ToolRunner packet 2696eaec7bfa44c08a62b99df46878aa returned 310 files / 1689 Python symbols, and three opening-source ranges verified against disk hashes and lines. This is adapter evidence; fresh GPT review and live transport acceptance remain pending.

### Fresh director conversation evidence
GPT in new conversation 6aef7bc6-2348-83ed-9872-a7389d4c9b7a read the actual project_brief attachment and correctly identified the standalone studio and measured parser limits. It requested four source ranges. Actual isolated Engine task 6ba47bcda6dd46f3b49c48f03236a8f4 returned them in 1.42s without model inference; task remained waiting_review. One source was omitted by the bounded feedback packet. Added task_source (HTTP/MCP) to retrieve an observed source action without rereading/rerunning and preserved total_lines. All four source hashes and requested line texts checked against disk, returned to GPT for review. Six source-feedback tests passed in 0.07s. Transport here is manual relay; unattended PLAY/MCP remains unproven. No new APC code reused.

- 2026-11-07: targeted atomic source-request API regression: 1 passed (20 deselected).
  Fresh GPT chat 6aef7bc6-2348-83ed-9872-a7389d4c9b7a reviewed the recorded Engine
  sources and correctly separated declarations from unproven orchestration;
  requested a second bounded range set. This was manual relay, not PLAY automation.

- Live production Engine source retrieval 735b886f11ed4f62a8ae1cbb650e091d: waiting_review in 3.22s. Real public MCP get_task delivered evidence. All eight recorded source ranges matched original files and SHA-256; three omitted ranges retrieved from live HTTP source route. New-tool public discovery and automated PLAY remain unverified.

### Mapping-only acceptance continuation
- Fresh GPT chat directly called existing MCP project_context, context_search and
  context_expand (reported six calls in 26s) and returned source-grounded paths/ranges.
  UI response observed; a server-side receipt was not yet enabled for those calls.
- Added context_access receipts for future direct HTTP and runner reads.
- Added bounded context_read guidance/PLAY envelope; existing Engine executes it
  without inference. Real isolated map task 5f2e61dbec38410b91c82c4b6259b301 completed
  to waiting_review in 0.76s, with project_brief action and 310 source-policy files.
- Focused context_read/brief regression: 3 passed, 15 deselected. Earlier guidance/
  protocol regression: 16 passed. No live automated PLAY claim.


### 2026-11-07 PLAY objective conversation continuity
Live mapping acceptance exposed that starting a bounded objective created a second local chat for an already linked GPT conversation. Sending failed at the ownership check before composer submission. Start now reuses the linked local chat, rejects cross-project reuse, and includes the current PLAY protocol. Focused fixture covers same-chat continuation and project isolation; live acceptance still pending. No Ember Video services or media execution are required for indexing.

Live PLAY GPT requested context_read brief with a wider read-tool allowlist. Guidance now intersects that list with the single selected tool; explicit exclusion still rejects. Two focused tests passed. A rejected pre-dispatch guidance step now becomes failed rather than leaving a queued orphan. Initial live attempt executed no tools; acceptance continues after reload.

2026-11-07 live PLAY loop completed in linked chat e249a777ce6d46bbb6a28bf2820991b1: GPT requested brief, related metadata, then four hashed source ranges; local runner returned results automatically and GPT produced a source-backed map. Tasks 973b29dbce5942679acfac676933a125, 06dd978fe882467fb6c70b4f33510aa5, 6a75df94c60249af9765dbb7ffefc5a8. No local inference or project mutation requested. Evidence: play-map-runner-evidence.json and play-map-director-final.txt in the recovery audit directory (not committed). First two steps also recorded an unnecessary scope-rejected project_context bootstrap; deterministic context_read now skips that bootstrap. This final cleanup still awaits normal deployment. MCP direct retrieval was observed earlier; full release/publication remains pending.


### 2026-11-07 direct MCP mapping acceptance
In the connected GPT conversation, three actual MCP calls completed: project_context, context_search (project storage/versioning), context_expand (ember_video/projects.py lines 120-206). Server context_access receipts confirm all three HTTP-backed calls; GPT described save/revision/current/history behavior and explicitly separated source verification from runtime execution. No Git access, media execution or local inference was requested. Receipt evidence is stored outside the repository at E:/AI/audits/recovery-directed-20261107/mcp-map-access-receipts.json. PLAY separately completed brief -> related -> exact source -> director review automatically. All five returned PLAY source hashes independently match current files. New convenience MCP wrappers may remain absent from existing client catalogs; the existing direct context tools were the tested route. Publication and the final bootstrap cleanup deployment remain pending.

Final deterministic context bootstrap cleanup deployed by normal shutdown/start. Three focused context_read tests passed in 0.77s. PLAY completed at review_ready before shutdown; after restart its bounded run is stopped, with the linked conversation preserved. Ollama reports zero loaded models. Full goal remains active pending coherent versioned Git publication and final completion audit.

2026-11-07 shared director contract clarification: 19 protocol/guidance fixture tests passed in 2.88s. These checks do not constitute a new live transport test or universal enforcement of all generic actions. Existing live map/source acceptance remains the evidence for the bounded deterministic path.

2026-11-07 release check: 68 focused context-mode, project-brief, source-feedback and source-contract fixtures passed in 17.80s. Current production UI displayed 310 indexed/unchanged files, fast mode, and successfully searched `save projects.py` and expanded its original save/revision code. This was read-only UI verification, not an Ember runtime test. git diff --check passed.

### 2026-11-07 SelfDevelop development verification
- Five focused tests passed (session persistence, retry identity, review gate, unscoped execution rejection, MCP correspondence, no-progress regression).
- Actual Engine/ToolRunner in isolated state read this repository through project_brief in 0.734 seconds and returned waiting_review; no model inference was needed. Evidence: E:/AI/audits/selfdevelop-acceptance-20261107/result.json. This was a locally supplied director instruction, not a live ChatGPT/MCP conversation.
- JavaScript syntax checked. Additional provider authentication, complete self-restart/rollback and deployment are not validated by these tests.

- Reloaded idle Hub/MCP services. Live routes returned HTTP 200 and all four SelfDevelop tools registered. In Codex IAB, opened AI connections and Claude MCP setup: shared endpoint, OAuth instructions and unverified-provider notice rendered correctly. No provider login was performed.

## OmniRoute research validation — 2026-11-07

- Verified 72 unique provider IDs after excluding authentication-method entries; preserved exact upstream LICENSE bytes and recorded SHA-256 for nine reviewed source files.
- An initial exact-license assertion detected differing file bytes; replaced the local notice with the upstream bytes and reran successfully.
- Source inspection only: no provider connection, multi-agent execution, PLAY adapter or production acceptance test performed for this research step. No services restarted or models loaded.

## 2026-11-07 — delegation development verification
- Five focused delegation/SelfDevelop tests passed (2.46s). Covers durable state, stale revision rejection, review gates, mock parallel workers/dependencies and credential-safe errors.
- Actual Ollama 0.5B API worker returned a proposal; unloaded immediately. Existing local Engine ran project_brief and stopped at waiting_review with a recorded completed tool action. This fixture had no populated index; it proves routing/execution, not correct project mapping. The director was the test harness, not live GPT. Proposal quality was imperfect and was narrowed by director instructions; no claim of autonomous comprehension.
- IAB at isolated port 18983 verified provider card rendering, editing and saving a director name. Registered MCP adapter functions then read that UI-saved profile and saved another profile through authenticated test HTTP. This is adapter integration, not public ChatGPT end-to-end acceptance.
- Reported parser toast traced to missing BridgeController in the lifespan-disabled QA launcher; corrected launcher returned HTTP 200 for chatgpt/status. Node fixture confirmed HTTP 500 plain text gives a readable error without its raw body, and normal JSON still works. app.js/delegation.js syntax checks passed.
- Screenshot: E:/AI/audits/delegation-acceptance-20261107/provider-cards.png. Runtime fixture evidence remains outside Git. Production activation, public MCP/PLAY director acceptance, interrupted-dispatch recovery and complete multi-provider orchestration remain pending.


## APC/SelfDevelop audit — 2026-11-07

Source-only audit: all 24 selected APC files matched pinned hashes. Real ChatGPT MCP task efda4497e65d44d3a278f29e268a4714 failed before any action (local model manually unloaded; free-form inspect submission). Gateway refresh changed its live catalog from 78 to 86 tools; the same ChatGPT chat still reported 68. Client discovery and candidate repair remain in progress. No full self-activation acceptance.

## SelfDevelop pause checkpoint — 2026-11-07

Real ChatGPT/MCP created candidate `4d9dda844bfb477b921375cef1714ce9`; revision 4 is saved, not deployed. Candidate tests: revision 1, 52 passed/1 failed (20.27s); revision 4, 8 passed/1 failed (4.70s). Failures use outdated MCP call signatures lacking a valid chat_id; these are not passing suites. The malformed-guidance and baseline-path regressions passed, but review gaps and full activation acceptance remain. See [handoff](docs/SELFDEVELOP_HANDOFF-2026-11-07.md). At pause: no queued/running/verifying tasks, no loaded Ollama models; temporary test server stopped. No new tests were run for this documentation checkpoint.


## Unreleased — 2026-11-08: SelfDevelop exact commands

Added selfdevelop_command (MCP) and POST /api/selfdevelop/{chat_id}/command. The director supplies one explicit command, shell and timeout in an existing SelfDevelop chat. The local task runner executes it without local-model rewriting, records the action/output, and waits for director review. Reused request IDs return the original task; conflicting content is rejected. Pending/failed commands are not automatically replayed. Guidance is validated before new task creation; unresolved SelfDevelop turns block orphan followups. Same-task request_changes accepts waiting_user while preserving revision and uncertain-action guards.

Validation: recovery/guidance suite 28 passed at isolated candidate revision 1; six exact-command tests passed at revision 4, including real PowerShell execution through Engine with model calls forbidden. After user-authorized one-time bootstrap and service restart, live task 90fb9378e5214734963d433f8465048a executed one run_shell and returned SELFDEVELOP_LIVE_EXACT_COMMAND_OK; evidence was inspected through MCP. The new command was submitted via the authenticated local API because this chat cached the earlier MCP tool list. A fresh MCP tool-list/session is needed to expose selfdevelop_command to this client.

Limitations: this is not full autonomous SelfDevelop acceptance. Automatic control-plane deployment, rollback/restart recovery and corrected-command retry remain incomplete. Image transfer and Desktop shortcut repair remain pending. Preserve the current worktree and review changes before Git publication.


## Unreleased — 2026-11-08: correction of exact commands

Added selfdevelop_command_correct and POST /api/selfdevelop/{chat_id}/command/correct. A director can submit a corrected command for the current waiting_user/waiting_review task with an exact task revision, stable correction ID and reason. Original goal and previous actions remain intact. Atomic event/queue update records prior action IDs so only the new command runs; uncertain pending effects and stale revisions are rejected. Timeout accepts 1..180 seconds to match the existing executor.

Validation: candidate revision 5 passed all eight command tests, including real Engine/PowerShell failure (exit 7), same-task correction, successful new output, no model calls, idempotency and pending-action rejection. The live agent installed the four changed files using base-hash checks and backups under E:/AI/audits/selfdevelop-correction-v5. Read-back hashes matched the candidate. Automatic scheduling of restart was rejected by approval review with blocked by policy; no retry or bypass was attempted. Live correction acceptance awaits user restart. Full autonomous self-upgrade/recovery remains incomplete.


## Unreleased — 2026-11-08: reject syntactically broken self-updates

Corrected a malformed app.py route introduced in revision5. The earlier eight command tests did not import app.py and were insufficient evidence of server startup; the failed deployment was rolled back with user approval. Exact candidate patches now reject malformed Python before publishing a revision; candidate test certification parses every Python source, including modules outside selected tests. Candidate revision6 passed 39 tests including app import, actual command execution/correction, and syntax gate regressions. Agent installs eight reviewed files after all-source parse and hash checks, with backups. Live correction route awaits normal service restart; full control-plane automatic deployment/rollback is still incomplete. Desktop English Start and Stop All Services links were created/read back through agent actions; shutdown was not executed by the director.


## SelfDevelop control-plane revision12 — 2026-11-08

The local task runner applied exact director patches in an isolated candidate. Earlier real-process runs failed: Windows venv process identity differed from the launcher and psutil reported bound listening sockets as NONE. Corrections retain exact workspace/module identity, recognize the configured runtime, and require HTTP health from the newly launched process family.

- Candidate revision12: tests/test_control_plane_processes.py and tests/test_control_plane_update.py: 10 passed in 13.87s. Two tests launch real isolated FastAPI service pairs on temporary ports: successful source update and intentional import failure followed by restoration of old source/services. These are isolated process tests, not a production restart.
- tests/test_development_api.py, tests/test_selfdevelop_commands.py, tests/test_selfdevelop_recovery.py: 18 passed in 7.13s.
- Local agent installation task e134b565de9b45bfb81cffcbeebc4c15: exact hashes and Python AST checked before seven file replacements; backup and readback completed; restart_performed=false.
- Failed-run leftover isolated processes were stopped through the local runner; no remaining targeted processes. Production Hub returned HTTP200.
- Pending: actual production activation, MCP reconnection/status retrieval, external discovery of new tools, autonomous-model self-development, and real requested-image transfer. None is claimed completed by these checks.


2026-11-08 candidate revision13: tests/test_worker_guidance_packet.py and tests/test_coding_worker.py: 6 passed in 3.34s. Covers compact payload, changed guidance rejection, source scope, unchanged response and syntax correction. No real inference tested. One historical packet inspected was 54,376 bytes total and 5,139 guidance bytes; this does not prove guidance size caused its failure.


2026-11-08 Mellow Guard naming: local runner appended and read back the requested service name in README, CHANGELOG and VALIDATION. No behavior change or additional runtime test; production activation remains pending.


## Real Mellow Guard update ? 2026-11-08

Local task e67da81a7a6f4cb0aab3558c83dea4ff applied isolated candidate 44084fdcb7734d9e8fd74e251cde8f62 revision2. Nine status/recovery tests passed in 2.03s. The old negative restart-capability assertion was updated for the new supported behavior; local runner task 779b2c24c71e4d8f818813598a067bda ran that updated file: 2 passed in 0.83s. No claim that the original negative assertion passed.

Product control-plane prepare/activate endpoints staged and launched update 2e6b8031b2ad4e509da4a1e70c80749d. Its independent supervisor PID20444 exited with durable ACTIVE_VERIFIED. A fresh authenticated status request confirmed that state. A subsequent call through the external MellowCodex MCP connector returned supervisor=Mellow Guard and control_plane_restart_supported=true in the same linked chat. This verifies real Hub/MCP source activation and reconnection. Activation used the product HTTP endpoint because this chat's discovered tool catalog still lacks the new wrappers. All-service/desktop restart, dependencies, real production failure rollback, standalone autonomous model development and requested image handoff remain unverified.


### SelfDevelop review safeguards ? 2026-11-08 (Unreleased)
A real Qwen Coder 7B trial fixed timeout validation but removed existing shell/command guards despite passing 15 scoped tests. Director review rejected that patch. A subsequent model correction returned unchanged source. The coding-worker instruction now explicitly preserves existing guards and requires reviewing unintended deletions; a targeted regression covers invalid shells, blank commands and oversized commands. These are risk reductions, not a guarantee of model correctness or proof of autonomous self-development. The final correction is director-authored and agent-applied in a candidate; production activation remains pending. Candidate regression: 22 tests passed in 10.13 seconds, including preservation of all three command guards.


Unreleased 2026-11-08: coding-worker packets now include the latest exact-command correction reason and request identity, without executable command payloads, while retaining the original objective. Previously the exact-command correction was recorded but omitted from the worker packet. A focused transport regression verifies latest-reason delivery; real-model correction acceptance remains pending.

## 2026-11-08: SelfDevelop failed-step director closure (isolated candidate)

- A director may explicitly close a terminal failed step after reviewing evidence, requiring owning chat, exact task revision, nonblank reason and stable request ID. The operation atomically enters the existing cancelled state, records an audit event, retains the original goal/result/history and never replays actions.
- Stale revisions, wrong chats, pending uncertain actions, active states and repeated closures with conflicting request IDs are rejected. Synthetic acceptance creates a failed step, explicitly closes it and completes a new step within that same chat.
- Candidate 0878dd3533db4547a22cacd2eea9910b revision 8: 30 focused tests passed in 9.97 seconds; verified true, source_changed []. Further edits require retesting the final revision.
- Refresh tools in ChatGPT resolved missing Mellow Guard prepare/activate/status and exact command tools. This new candidate is not yet deployed; supervised recovery does not constitute autonomous software development.
# Service recovery 0.15.3 — 2026-11-10

Real installed scheduled task executed successfully with LastTaskResult 0 and five loopback services reachable. Controlled interruption of the manually launched gateway (exact captured process IDs/command lines) recovered through the scheduled task. Real MCP model_memory_status succeeded afterward with qwen3.5:4b loaded and inference enabled. Repeated scheduled execution retained replacement launcher/child pair, avoiding duplicate launches. Broker readback: Running, Automatic after native approval. No reboot, locked-session, foreign-listener or hung-process termination test; no broad synthetic suite. Existing legacy Hub was not restarted. Git publication remains pending due to concurrent workspace changes.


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
Implementation candidate prepared. Focused regression and deployed UI/MCP/task-runner validation pending. No real channel connection is part of this acceptance.

Action Routes candidate passed 21 focused tests (4.94 seconds). Live UI verification exposed missing static allowlist entries; fixed explicitly. Live editor and task-runner acceptance still pending.
## 2026-11-13: Guard provenance report and diagnostic error classification
Guard status text/provenance update 3077e3863f8f4efb85d1ddf3f478293b ACTIVE_VERIFIED, candidate 217d6ae8dffb429396750f5df92bbec4 revision1: 16 tests passed. Live local '?????' returned a complete report with Guard supervisor uncertainty and diagnostic coverage. Safe nested exception classification update 11d51d262d314651958f635279e23ae6 ACTIVE_VERIFIED, candidate a3f4216511624d0e806aed4ab6be9ffb revision2: 12 tests passed. Live local report displayed 'ExceptionGroup (MCPError)' without raw credential or exception details. Independent connected Guard.status(service_id='hub') returned healthy=true, supervisor_healthy=false, observed_healthy=true; Guard's protected no-argument status does not accept an empty selector. Actual public health probe gave two HTTP 200 responses but a later independent public /health probe returned HTTP 503, so ongoing source intermittency is unresolved. Authenticated MCP continued to work; no forced network/service changes. UI click-through and fresh external ChatGPT client discovery not verified.
## 2026-11-13: Public health 503 event-loop deadlock correction
Confirmed original failure: direct external public /health returned 14/14 HTTP200 while synchronous status submissions returned public HTTP503, because async /api/chats/{chat_id}/messages called blocking Conversations.submit -> collect_report -> network(public /health) -> gateway /health -> Hub callback on blocked event loop. Direct /api/service-health already used asyncio.to_thread. Gateway optimization release 9a557bbaa98748948c36152af099a355 ACTIVE_VERIFIED with 10 passed; it alone did NOT fix full chat status. Minimal chat status offload release 9137b9b502a14c6a8f3487d48e8f522f ACTIVE_VERIFIED with 15 passed, preserving non-status behavior. After final release: live local '?????' and 'Status' both returned operational local services, available network and operational diagnostic coverage, without inference. Separate public route: 14/14 HTTP200 after Gateway update, 6/6 HTTP200 after chat update, correct product marker. Installed app SHA256 536722f4ff2f2b8b8095a09bb11357886c8bebf41a21e2d68be483b8a407682a. Noncritical latency spikes around 2.4s remain; sample results do not guarantee future third-party relay uptime. Physical reboot, external ChatGPT new-client auto tool selection not claimed. No user data migration or permission changes. Rollback via recorded Guard-owned independent control-plane release journal, not by restoring chat/task database.
## 2026-12-04 — 0.29.0 handoff verification

Focused source tests: `tests/test_task_handoff.py`, `tests/test_yak_handoff_adapter.py`, `tests/test_api.py`, `tests/test_conversations.py`, `tests/test_selfdevelop_start_objective_type.py` and `tests/test_selfdevelop_mcp_blocker.py`, 37 passed. The adapter test copied the actual MellowYak project-index scripts to an isolated temporary source tree and checked claim, prepare, wrong-token rejection, accept, retry, old-owner update rejection, new-owner continuation and retained events. The Hub tests checked same-project scope, stale revision, active task, pending action and idempotent acceptance. These are fixture tests; live MCP and installed-service activation require separate evidence.

## 2026-12-06 - Supervisor V2 ChatGPT-first development milestone

- Focused supervisor/binding regression: 54 passed in 25.61s after Project URL identity, later mirrored replies and local activity/failure observation changes.
- After independent ChatGPT advisory exchange, shared API/MCP and UI source integration: 56 passed in 26.43s (same three focused files, including two new real SQLite fixture tests). The new tests demonstrate persistent provider selection, preview, human confirmation, provenance, duplicate/stale rejection and pause without local inference or external sending.
- Actual browser UI rendering, client URL metadata discovery for opaque MCP keys, independent remote ChatGPT responses, automated feedback delivery and installed V2 acceptance have NOT been verified. No service restart or final release performed.

## 2026-12-06 - Supervisor V2 optional OpenAI API review (development)

Focused binding and supervisor tests: 57 passed in 26.53s. The added isolated SQLite and mocked HTTP transport test exercised exact preview approval, official endpoint and tool-free structured request, refusal without retry, persisted advisory result and duplicate rejection. No real API key was read, no remote request was made, and no actual provider response or live deployment was verified.

## 2026-12-06 - V2 existing browser conversation locator

116 focused tests passed in 38.58s (test_mcp_feedback_binding.py, test_chatgpt_bridge.py, test_supervisor_service.py, test_supervisor_service_release.py). Includes exact selected-tab URL revalidation and saved ordinary/Project URL restoration. The first source edit stopped on a PowerShell literal-matcher error after four scoped files were changed; the same task was corrected and the full targeted regression passed. No live browser tab or remote chat was accessed.

## 2026-12-06 - V2 observed reply context
117 focused tests passed in 38.63s across the existing four supervisor, binding and browser test files. Added isolated SQLite coverage for actual mirrored later reply excerpt, stable local activity evidence, no authority and stale review rejection after a new user turn. No actual external review or browser delivery was performed.

## 2026-12-06 - 0.32.0rc1 preview deployed and verified

- Reviewed candidate 830fb53d3f6c447ba3f6f4718c62cbc4 revision 5, source commit cd157a6df3d75ad8494096586b3fb90c50d7e56b. Exact original acceptance files restored; eight V2-specific test functions separated into test_supervisor_v2_preview.py. Initial candidate runner refused modified original test files. Subsequent runs 174 passed/2 missing imports, 175 passed/1 missing URL fixture import; import fixes preserve test AST bodies. Official candidate acceptance: 176 passed in 42.90s, exit 0, verified=true, no source changes; receipt test-143aaf5a8a3149e4ac04814e6cd74526.json.
- Official selfdevelop_prepare_update and activate_update: update fe3a92d04661446990b78a5e163e7d10, 14 exact changed paths, no dependency change. Activation request disconnected; journal reconciliation found STARTING, then ACTIVE_VERIFIED without replay. Post-activation MCP health round trip verified; Hub, MCP gateway, Guard, Ollama and desktop operational; SSH relay diagnostic remains unverified.
- Installed version import 0.32.0rc1; all 14 installed changed file hashes match tested candidate revision 5. Authenticated live supervisor and OpenAPI endpoints returned 200. New provider, external-preview, external-import, external-api-review and existing-tab connection routes registered. Previously supplied Project URL accepted on the same local chat, feedback_connection=url_saved_not_connected. Automatic feedback remains false. External client's cached tool catalog does not expose the four new provider functions yet.
- Preview is deployed, but no actual independent remote ChatGPT review or automatic feedback delivery has been verified. Original supervision completion criteria remain open; this is not final 0.32.0 acceptance. Computer not shut down.

## 2026-12-06 - Independent MCP review handoff
Focused new handoff test passed in 1.41s. Exact human-approved preview retrieval, approval rejection and expiry verified with isolated SQLite. Original acceptance tests unchanged. Two initial patch matchers failed before writes; corrected source edit succeeded. No live second-chat reviewer or automated feedback delivery verified.

## 2026-12-06 — RC3 integrated preview active

- S1 db71668aebd95783ab08e24eb1c9a5d020dab69f, S2 4e63c8d4fd967aec03b11fd20a568d98e52a13ef, S3 f9355885ce2634a0cb8ca869ac417ebae71477e6 merged without conflicts. Integrated release source 5677d230e57a64c083625f2498c5b9d7ad8a2bdb.
- Candidate bdb667e09a6948069b76a21fb3601af1 revision 2. First suite 181 passed, one isolated route fixture missing app.state.bridge; corrected fixture initialization only, assertions unchanged. Official candidate test: 182 passed in 54.12s, verified true, unchanged original acceptance files, receipt test-37a8cfe2d3464105b0744f14b901645f.json.
- Guard update 6fa23774429c41218bfac396ac39693e ACTIVE_VERIFIED. Activation call disconnected; same journal observed STARTING then ACTIVE_VERIFIED, no replay. No dependencies changed. Installed version 0.32.0rc3 and all 12 changed file hashes verified. Live authenticated OpenAPI confirms all four review exchange endpoints; supervision view includes confirmed external annotation.
- User requested deployment before separate live feedback test. Live independent ChatGPT session, reviewer identity, actual delivery and GUI acceptance NOT_RUN. Integrated preview installed, not final 0.32.0 acceptance. No computer shutdown. New connector tools may require normal client refresh.

## 2026-12-06 — RC4 concurrent monitoring / lifecycle source acceptance

- Source commits: 81b65214a27bd1c17c726775df774c0a681549a6 (independent service admission); 07216901f7e6fb73c7a45b1306c36ebdd6eef792 (lifecycle and atomic plan revisions); a5a91e8984c6ada753bb2a882ecd49375e22e919 (API/MCP/UI and scheduler); 95b3e0bad4ada0f5ce79240734a0d1fa2d203fb9 (focused acceptance).
- Actual focused command: python -B -m pytest -q -s -p no:cacheprovider tests/test_supervisor_multi_lifecycle.py. Task 1e00a315da5148d4ac85964bafd9bb19 revision 11, reviewed revision 12. Result: 1 passed in 1.96s, exit 0. Two independent active records, both evaluated by one scheduler tick, cancellation of A leaves B unchanged, persisted state survives reopen and B completes. Real isolated SQLite and recorded fixture evidence, no external sends.
- Initial run failed in fixture setup because the second temporary project directory did not exist. Corrected directory creation only, preserved every assertion, ran the same focused test successfully.
- Python AST, JS syntax and Git diff checks passed in implementation steps. No claim of new full suite, complete lifecycle acceptance, GUI runtime, actual remote feedback or installed RC4 verification. The previous RC3 suite is historical evidence, not RC4 acceptance. No dependency changes.
- This action publishes source/version/docs only. Official candidate preparation, required validation and Guard activation are separate subsequent actions. Existing installed RC3 and live supervision records remain unchanged.

## 2026-12-06 — RC5 shared feedback reservation

- Source fix dc7c22cc4474e36842620ee5b4415437950b70df.
- 44 passed in 25.37s: test_supervisor_feedback_lane.py, test_supervisor_multi_lifecycle.py, test_supervisor_service.py, test_supervisor_service_release.py.
- Isolated fixture verifies two authorized feedback configurations, exclusive persisted reservation, uncertain delivery fencing, simulated receipt and release. No actual remote message sent.
- Existing RC4 was independently installed and verified; live RC4 registration/cancellation isolation and partial-step recognition succeeded. RC5 deployment and live feedback receipt remain separate acceptance.

## 2026-12-06 — RC6 feedback-only binding

Source 0c32efd62f61b066c41a0b7999d3b5a32a45ff39; task 2525eadf26034dbf843d816690cd88af. 11 passed in 3.04s, exit 0, test_supervisor_feedback_bind.py and test_mcp_feedback_binding.py. Node syntax check passed. Real SQLite, simulated browser; no actual remote send. Live owner UI binding and delivery remain unverified. Browser selection is explicit and shared; no automatic switching among competing supervisors.

### RC6 installed acceptance — 2026-12-06

- Candidate b84e3766e8504613af0d65816642315a revision 1: 14 passed in 8.32s, verified true, test-a1c457caade54c538df9226ace9ee7c1.json.
- Guard update e64bff2f8f614e39a6149130208ba720 ACTIVE_VERIFIED. Activation transport returned INVALID_ARGUMENT during restart; reconciled same journal STARTING then ACTIVE_VERIFIED without replay.
- Installed 0.32.0rc6 and six exact file hashes matched. No dependency changes.
- New owner UI feedback-bind route and button are installed. Actual browser observation and remote delivery NOT_RUN. Explicit local owner connection is required; no change to continuation gates or user consent.

## 2026-12-06 RC7 supervisor UI trigger

- Installed RC6 served index, shell.js and supervision.js byte-identically; shell nests schedules and old insertBefore used the wrong parent.
- Isolated Edge DOM fixture ran the complete supervisor script and verified one visible trigger after new-chat, dialog, handler and no JS errors. Live desktop UI and connection still require acceptance.

## 2026-12-06 RC8 status advisory

- 36 focused tests passed in 17.80s. Owner confirmation, exact turn, blocked state, no duplicate for same reply, mocked receipt and existing supervisor regression verified. No live remote delivery claimed.

## 2026-12-06 RC9 lifecycle restore

- Five focused tests passed in 5.28s, covering restore, stale revision, explicit confirmation, rejection of cancelled records, MCP/API integration and existing concurrent supervision/feedback reservation. No live archived record modified.

## 2026-12-06 RC10 compact MCP proposal

- 38 targeted tests passed in 17.46s. Exact request and anchor, deterministic plan, idempotency, rejected invalid criteria/cross-chat anchor, no automatic execution, MCP/API integration and existing restore/supervision regressions.

## 2026-12-06 RC11 connection reconciliation

- 19 focused tests passed in 5.23s. Initial MCP route fixture used an invalid synthetic chat ID; corrected the ID only. Existing target metadata is observed without selecting, opening, reading conversation content or sending. Connection state does not confer delivery authorization or prove authenticated idle readiness.

## 2026-12-06 RC12 informational advisory

- 26 focused tests passed in 13.49s. Isolated SQLite verifies stable advisory identity, persistence across restart, stale and inactive rejection, MCP/API routing and existing feedback regression. Caller acknowledgment is not proof of remote browser delivery. No live external message was sent.

## 2026-12-06 RC13 target registry

- 70 focused tests passed in 16.72s. Existing bridge regressions plus ambiguous targets, pending message preservation, exact newly opened target and independent per-chat connection inventory. Tests use isolated stores and simulated browser targets, not live message delivery.

## 2026-12-06 RC14 native browser setup

- Live failed PLAY setup created one local test chat and one blank homepage; no verified bootstrap delivery. Existing composer selector uniquely matched; fresh CDP attach 0.547 s, inventory 0.156 s, renderer observation 0.032 s. Stale persistent transport is a hypothesis, not an established cause. 65 focused tests passed in 14.12 s after hardening. No live send or retry performed by these tests.

## 2026-12-06 RC15 bootstrap invariant

- RC14 live attempt reached ready, then reported bootstrap submission_uncertain, outbound preparing, and waiting_task without task_id; no receipt ID. 61 focused isolated tests passed in 19.89s after invariant fix. No live submission was replayed. Full live feedback acceptance remains blocked by uncertain delivery.

## 2026-12-06 RC16 outbound identity

- Live RC14 legacy attempt had no persisted target; both observed homepages were empty. No global non-delivery conclusion. 71 focused tests passed in 15.54s after correcting two fixture page constructors to include URL. No real message replay or delivery verified.

## RC16 revision 3 acceptance correction

- Candidate 5cc0081d5f74432aaaf051e8df55e091 revision 3: 75/75 tests passed in 17.05s, verified=true. Original acceptance test bytes restored, verified hashes unchanged; sender uses fresh observed URL plus same page/target/instance checks. No live message delivery yet established.
## 2026-12-07 - Stage 4.3 owner-approved dispatch source

- Guard release `0.1.1-ca6bd0a3b6874b27` completed owner handover with `ACTIVE_VERIFIED` and ordinary-user start. No Hub Candidate 23 test receipt, Hub activation, protected broker upgrade or two-session acceptance followed; the user declined the mandatory Guard candidate test gate. No further tests were run after that decision.
- Later authorization to install and deploy required Guard's exact candidate gate. Candidate 23 failed only because its staged test snapshot contained the old fixture (14 passed, 1 failed). Candidate 24 refreshed that fixture and passed 15/15; receipt `7ffd984129178c65bc474ec22d7725d142c92baedfeefb386a2245975ee3b242` bound the four files. Guard update `3dcf5a6cfe0a4bf48b1ec8a4989a3fb4` reached `ACTIVE_VERIFIED`. Protected OwnerBroker upgrade completed with expected binary hash and running service.
- Requested launch-only acceptance: MellowCodex desktop status was `operational`, owned and ready; `desktop_open(show=true)` reported shown; status readback showed the same PID 2716 with `visible=true`. This does not verify two-session advisory delivery or revocation; user acceptance is pending.

- Native OwnerBroker source compiled to all three Windows executables; no protected installation or service restart was performed. The installed binaries remain unchanged.
- Focused Python test `tests/test_supervisor_service.py::test_existing_browser_lane_dispatches_once`: 1 passed. Fixture proves denial before owner approval and one send after approval, including the existing send-time callback. This is not a live browser or two-session acceptance test.
- Existing pairing diagnostic tests: 18 passed before this additional dispatch change. They do not prove protected authorization or delivery.

## 2026-12-07 - Stage 4.4 scoped MCP status activation

- Guard Candidate `41d1cb20358f4c1f98e0408502b352ac` revision 27: pinned `test_supervisor_service.py` gate 15 passed in 11.68 seconds, verified receipt `0af75e5b6ad48e221e7c0c0b99d37cde460b915beff6103ff822936749854667`. This is fixture evidence for code and authorization boundaries, not live browser delivery.
- Guard update `b3e4daadb8d3471daa2bda9a3b9427a7`: `ACTIVE_VERIFIED` for four Hub files. After the user refreshed the ChatGPT plugin, a live `execution_supervisor_authorized_status` MCP call in ChatGPT returned `connector_authenticated=true`, `consent_matches=true`, `advisory_only=true`, `remote_sent=false`, `continuation_authorized=false` for the exact saved chat/URL. Its lifecycle was `paused`, hence `advisory=null`. No browser message or automatic continuation was tested.


## 2026-12-07 - Stage 4.5 Guard deployment verification

- Existing Guard update `b3e4daadb8d3471daa2bda9a3b9427a7` independently returned `ACTIVE_VERIFIED`, approved, with manifest `13167fc28a7a09e1b4ea1788fb603c96e67c3be487a9767925cc18de135d6b2c`. Candidate 27 previously passed the mandatory gate 15/15. No redundant deployment was needed.
- Guard Hub status: healthy, supervisor_healthy and observed_healthy all true. SHA-256 comparisons of hub/app.py, hub/bridge_controller.py, hub/chatgpt_bridge.py and hub/mcp_gateway.py matched installed files against published source 934a648.
- Focused isolated regression: 44 passed in 12.35 seconds (supervisor service, scoped status, connector pairing, consent match, OAuth identity). Evidence: task 5315f219d1b44a94976e9848b56f1fd5.
- Stage 4.5 testing/deployment verified for the existing scoped status release. Stage 4.6 live acceptance remains separate: active non-null advisory not yet verified; no browser submission or automatic continuation was performed.

## 2026-12-07 - Stage 4.6 live scoped advisory acceptance

- New, separate ChatGPT conversation `https://chatgpt.com/c/6b16a0bd-25b4-83ed-9aa4-b2c181d15a90` paired to local chat `d526736b91cb48cea4d35769b46bc68e` through the protected owner control. The initial consent check failed because the URL field contained an extra label; after the owner corrected it and confirmed the exact grant, `broker_verified=true`, `consent_matches=true`, `connector_authenticated=true`.
- Read-only task `d5daa062fdad4464b81aab7c82846766`, action `08d63985f48a4963ab0a7b86a811bed7`: first document title returned `# Execution Supervisor - 0.31.0` with exit code 0 and was reviewed done. The second document read was deliberately not run.
- Real ChatGPT MCP `execution_supervisor_authorized_status` returned a non-null advisory: `classification=incomplete`, `verified_steps=[read-supervisor-title]`, `ready_step_ids=[read-validation-title]`, and two pending second-step/final criteria. `lifecycle=monitoring`, `connector_authenticated=true`, `consent_matches=true`, `advisory_only=true`, `remote_sent=false`, `continuation_authorized=false`, `goal_verified=false`. Subsequent Supervisor status still listed only the first task and `recommend_send=false`.
- This verifies the requested active partial-progress advisory, exact pairing and absence of automatic delivery/continuation. It does not test sending a browser status message. No code change or redeployment was required. Full Stage 4 handoff: `docs/EXECUTION_SUPERVISOR_STAGE4_HANDOFF.md`.

## 2026-12-07 - Stage 5 continuous local monitoring

Source task 3d78f5bff0f64be6b961fc1d9b5e34d9: 9/9 focused pytest regressions passed in 18.92s, exit 0. New tests exercise the actual asyncio watcher with an active unrelated engine job and a stalled PLAY coroutine, real isolated SQLite, cancellation of the owned monitor, no periodic send, current working/pending-effect status and final completion after reconciliation. Existing multi-supervisor, pull-advisory and scoped-status tests unchanged and passed. This is isolated source evidence, not proof of a live deployment or remote delivery.
## 2026-12-07 - Guard product scope source verification

- Focused scope/staging check: 10 passed in 0.27 seconds. It staged a previously unknown nested Hub module in an isolated candidate without writing live source; escape paths, protected directories, unapproved extensions and arbitrary test targets were rejected.
- Existing pinned-test runner check after the policy change: 5 passed in 2.63 seconds. These are isolated source tests, not an installed Guard release or Stage 5 deployment receipt.
- The existing PowerShell installer policy accepted the fixed `hub/**`, `tests/**`, `test_*.py` product scope with the current independent test interpreter. No protected installation was changed by this check.
- Owner installation and Guard handover were completed below.

## 2026-12-07 - Guard scope activation and Stage 5 deployment

- Owner-installed Guard release `0.1.1-31fb6310bd9c7b92` completed the official handover with `ACTIVE_VERIFIED`. Its installed policy permits ordinary `hub/**` and `tests/**` product files and `test_*.py` targets, while retaining protected-directory and path checks. The prior release remains available for rollback.
- Guard staged exact Candidate `45c98f04b60340108f68c2b47deffe79` revision 28 for the two Stage 5 Hub files and new monitoring test. Mandatory pinned test passed 3/3 in 13.41 seconds; verified receipt SHA-256 `96ddd0cd89d5178d71d69e3bfe579df87fc08b40264552ea3395ba5aeb4b2286`.
- Guard update `88d4f265c8a943db9c744b94c706887c` was prepared, approved and activated; status `ACTIVE_VERIFIED`. Installed hashes of `supervisor_service.py`, `bridge_controller.py`, and `test_supervisor_stage5_monitoring.py` matched the staged candidate. Hub status: `healthy=true`, `supervisor_healthy=true`, `observed_healthy=true` with owned PIDs 18204 and 22224.
- This verifies installed code and service health. The Stage 5 watcher behavior was verified by the focused source tests above; no new remote browser delivery or automatic continuation was claimed.

## 2026-12-07 - Stage 6 advisory profile extension

Focused tests/test_supervisor_stage6_profiles.py: 2 passed in 1.52s, task 6d37d008bda3492ca23872383f16edd8, exit 0. Isolated real SQLite tests verify persistence, applied template revision snapshots, mandatory plan preservation, provider context, pause preservation, exact target resolution and candidate revision-bound duplicate test hints. No external review delivery, new remote chat creation or live product acceptance tested.
## 2026-12-07 - Stage 6 session interface source check

- `tests/test_supervisor_stage6_sessions.py`: 1 passed in 0.95 seconds after correcting the fixture assertion to use the anchor task ID. It checks existing-supervisor idempotency, exact linked worker URL, no invented reviewer session, provider capabilities and refusal to replace another objective.
- Python syntax compilation succeeded for the four changed runtime modules. A subsequent source change reuses a current annotation before local inference; the exact staged Candidate 30 passed its mandatory test (1/1 in 1.34s, receipt SHA-256 `5cb617fc05c13b62d2f2dd6bab0320a18e7b322ecd2364720c687746ebc69014`).
- Guard update `ab26106a5d5b4413bf84b4bce2b62b8f` reached `ACTIVE_VERIFIED`; all five installed file hashes matched the candidate. Hub status returned `healthy=true`, `supervisor_healthy=true`, `observed_healthy=true` with owned PIDs 2672 and 21316. Tool discovery in this chat still lacks the three new MCP names; normal client connector refresh and one live functional flow remain unverified. No independent ChatGPT reviewer or remote feedback delivery is claimed.

## 2026-12-07 - Stage 6 active-work review source check

- Focused isolated SQLite test `test_supervisor_stage6_concurrent_review.py`: 1 passed in 1.64 seconds. A running task stayed running while the tool-free review analyzed recorded evidence with custom guidance; its next-step field was suppressed and the current annotation appeared in MCP pull with `continuation_authorized=false`. The existing session/provision regression passed 1/1 in the same focused development round after its profile update.
- This test is source evidence; live model inference, remote ChatGPT reviewer and browser delivery require separate acceptance.

## 2026-12-07 - Stage 6 active-work review deployment

- Guard Candidate `bbe3781473ef45839df4f23a712f6fb8` revision 31 passed its exact pinned test 1/1 in 2.33 seconds; verified receipt SHA-256 `60853af65c396662fc584c39268395fba7a8d6747ef160bf10e055dcc69cce8b`. Guard update `a238517a42774119a2fa503e74edb667` was prepared, approved and activated as `ACTIVE_VERIFIED`. All seven installed runtime files matched the candidate hashes. Health returned `healthy=true`, `supervisor_healthy=true`, `observed_healthy=true`.
- A live authenticated request to the installed Hub returned the existing read-only Stage 4.6 fixture's saved local supervisor session and then its current partial-progress advisory: classification `incomplete`, one verified step, two missing criteria, `remote_sent=false`, `continuation_authorized=false`. This verifies service availability and current advisory readout after deployment; it does not exercise local model inference during an active task.
- Ordinary ChatGPT reviewer chat creation, automatic remote delivery, new MCP tool discovery in this client, and a live active-work model review remain unverified. Stage 6 remains open for those acceptance conditions.

## 2026-12-07 - Stage 6 live MCP acceptance and review-now route repair

- Fresh external MCP catalog exposed execution_supervisor_templates, execution_supervisor_session_status, execution_supervisor_provision, execution_supervisor_review_now and the new profile tools. Actual templates call returned five built-ins; session_status read the initially unconfigured integration chat b543003a89ea4848bc5057135a3e29ca. No connector authorization changed or disconnect required.
- Dedicated read-only local fixture: first task 0783be8513b54d22aee5610e8b883e49 read the EXECUTION_SUPERVISOR.md heading; actual recorded action b8b00387787247138a2215f5506c1438, exit 0, approved. Provision returned supervisor 7eebed4eda0d5a43294d5fac6f47bd28, local provider, loops+implementation snapshots and custom guidance, revision 1, remote_sent=false. Step 1 verified at rev4; step 2 and final criteria open. Second task f75db00e1c214930a7a8b2889c158def was observed running at supervisor rev5. Live pull advisory 853f2818ab72a71ffec1a2a9a9331a0bf4b6f8a1515ca4662a941dfac42bfea7 returned working, one verified step, two missing criteria, goal_verified=false, remote_sent=false, continuation_authorized=false, semantic_review=null. Explicit review_now returned generic MCP INVALID_ARGUMENT; no live model review was recorded. Second read action 0c2aee084bee440e8f5d7d0a7647c78d returned the actual VALIDATION.md heading, exit 0, approved. Both steps verified and fixture done at rev10. No browser action or delivery claimed.
- Source inspection confirmed the review-now handler referenced review_status without importing it in that handler. Exact correction and focused route regression published as 7aaab47d436971eacbdce045c0ef3ccdbe78c312. Guard candidate 4585505e8fb748a2bd46c5aab1d2cba2 rev32, mandatory test test_supervisor_review_now_route.py 1/1 in 2.08s, receipt SHA-256 03d29052fa5b568ec9194c83457cb95f9df6b2320f2865dd25dc951f96d5056a. Update 8cf43b035e0d4f2dae23a5506a3600ba ACTIVE_VERIFIED. Installed app.py SHA-256 1fccf2b1fe4515494b65c730ae861c4369d3f04baa59371a9a2792d93c02d1ef matched; installed handler has both imports. Guard hub healthy=true, supervisor_healthy=true, observed_healthy=true; owned PIDs 2672 and 9524. Post-deployment live session_status succeeded and confirmed completed fixture and no review/delivery receipt.
- Stage 6 remains IN_PROGRESS: live model annotation during active work not verified after repair. Completed fixture cannot be implicitly resumed or replaced on the same original request. Current integration chat has no saved URL; provider contract requires a separately user-initiated ChatGPT reviewer and independent owner-confirmed review sharing/confirmation, exact target binding and one-use status delivery. No separate reviewer identity, receipt, duplicate-prevention live proof or continuation authorization fabricated. New user-initiated dedicated test conversation with its actual URL and a fresh explicit read-only fixture request is needed for remaining live flow. Existing pending-action and pause/stop gates preserved. No new broad suite, no changes to Guard, OwnerBroker, Qt or Yak.
## 2026-12-07 - Stage 6 evidence binding correction

- Live defect confirmed through MCP: historical chat 5db94e8bc8d7471c8b7d970035f0c514, task 26851c86cad24df9af7c81aa32823cfc, revision 3 falsely completed two steps and both final criteria from action b4a2c5f4cf944981956f12d8eba6f485, although only EXECUTION_SUPERVISOR.md was read. Second predicate was exit_code=0 and truncated=false.
- Source cec35fc9e08727a6da5740dde64c7a43b7675829 published. Supervisor admission/evidence now rejects generic operational metadata alone; exact args_equals, source_task_id and source_action_id support explicit binding. One action owner per step by default; explicit reuse requires a matching exact action ID, named verified direct prerequisite and documented reason. Final criteria may match verified step evidence. Dependencies are gated before allocation. Comparisons are deterministic exact fields, not semantic shell analysis; ambiguous/numeric-only results without concrete binding fail closed. No change to the general V2 verifier, protected policy, Qt or Yak.
- Guard candidate b4f0716ecc2149e6809c3819ae8bf74f rev33; mandatory test test_supervisor_evidence_binding.py 4/4 passed in 3.33s, exit 0, receipt 0c704bdc7bb06771b1b21db5836e20d5650ee708490cbec2b51cc2ff31089214. Tests reproduce the weak legacy predicate, reject new weak admission, verify exact command and file path, independent action ownership, explicit prerequisite reuse and final evidence. Guard update b05a54a8a5994914b0b177c23baf07f4 ACTIVE_VERIFIED. All three installed SHA-256 hashes match the candidate. Hub healthy=true, supervisor_healthy=true, observed_healthy=false (supervisor_started); actual external MCP status call succeeded after update. Historical fixture remains unchanged at rev3, single task and original duplicated proof; not evidence of success. No new live acceptance fixture, model review, remote receipt or automatic continuation claimed. Stage 6 overall remains IN_PROGRESS.

## 2026-12-07 - Stage 6 live evidence-binding acceptance after repair

- Fresh local read-only fixture: supervisor 649c6fed8701512c47e8ebb8788ed82e, anchor a8e09f3b2a67435cab855d896665aa50. Step A action 4d52178b07d54ed1a33222091838db00; step B task 7a3d3faf0d2245ad8323a44c017db1a9, action 1230475be84d44b3a066bca513ed23c7. Provisioned with loops and implementation templates, exact action ID for A and exact command binding for B. At revision 13 only step-1 verified; while B running at rev15/16 only step-1 verified, two B criteria missing. Pull advisory 2d4bae537bc7660d5deac58a0606f9e56814edf2285af19d72d130cc974c3da2: working, goal_verified=false, remote_sent=false, continuation_authorized=false, semantic_review=null. At revision20 both distinct reviewed actions verified, no missing criteria, lifecycle done. Live evidence-binding regression acceptance PASSED; historical failed record not reopened or modified.
- Explicit review-now returned MCP INVALID_ARGUMENT during B. Targeted service log read identified LocalStateConflict: Supervisor changed or is paused; refresh status. Observed revision advanced from 15 to 16 while task remained active. This is a stale-revision admission conflict, not evidence of successful model inference or a timeout. No retry against uncertain/stale revision, no model setting or authorization changes. Completed fixture was not reopened. No new runtime patch or deployment made in this acceptance round.
- Separate worker chat 5db94e8bc8d7471c8b7d970035f0c514 remains historical rev3, saved URL not open, no matching binding, send_ready=false, feedback_authorized=false. Current integration chat has no saved URL. Independent reviewer exchange still requires a fresh user-initiated worker objective and owner-approved preview sharing, confirmation and exact-target delivery. No synthetic reviewer identity, receipt or automatic continuation. Stage 6 remains IN_PROGRESS; do not mark full acceptance until live active-work model annotation and independent owner-confirmed delivery are actually demonstrated.
## 2026-12-07 - Stage 6 resumed linked-worker acceptance and local model result

- Resumed the existing user-initiated worker objective, not a new fixture. Actual linked chat 5db94e8bc8d7471c8b7d970035f0c514, task 300a07b9d5ec4c6da8c8450712ca6fca/action f516b476cd5c4bb5942512f0f80b41f6, read-only heading marker verified and task reviewed from revision 5 to 6/done. New supervision 65e14127d4b7ceed4ac80812a5f018a4, loops+implementation, exact first action and exact separate second command. Normal new-objective registration archives the old closed supervision snapshot in plan events; no old task/plan/evidence was edited. New revision 6 verified step-1 only, step-2 and final criterion 2 open.
- Explicit review-now call returned generic MCP INVALID_ARGUMENT. Subsequent actual status and pull confirmed that the local model had completed and stored a current annotation at revision 7: qwen3.5:4b, classification incomplete, explanation that VALIDATION.md remained unread, next_step_id empty, advisory_only=true, context_digest 57b17d38b08eeb71f4ac692d0b60d5a540603b88ffc9e55baa9d746b9293ac90, pull advisory 40145fe54795839e2d69248037d25fe8e12197692b7e0117a33ba302407d7473. No retry. Transport/tool response anomaly not yet diagnosed; actual annotation was saved. Local semantic review of incomplete idle objective PASSED; active-work model annotation still unverified. No premature completion, no remote send, no continuation.
- User-requested provider selection changed to chatgpt at revision8; prepared actual external review preview at revision9, review_id f53a2ee9ddcd471da1b23b4202a64cbb, digest e8588abb4ee6b96bbfe8d3ba23da337bb55a6b7a3db94c83a293336a1dcec77c. Transport manual_review_exchange, remote_sent=false, advisory_only=true. Preview includes original objective, two-step acceptance, verified action and two missing criteria. External MCP fetch/submit requires independent owner-approved invitation and confirmation in existing owner UI; no supported chat-only owner grant identified. No sharing/approval/remote delivery or reviewer identity fabricated. Worker left active, step2 pending intentionally for external review. Reuse of saved URL verified, automatic identification of never-linked chat not verified. Stage 6 remains IN_PROGRESS under the user's no-local-UI/no-manual-URL requirement. No new runtime code, Candidate, deployment or changes to Guard, OwnerBroker, Qt or Yak.
## 2026-12-07 - Stage 6 review transport and exchange discovery correction

- Confirmed the previously saved local review followed a gateway ReadTimeout (diagnostic task 8b6ca56323c14b8d80c8cc819d7050c8). The gateway used its 15-second default for review-now. Source 858388447a5e0c3bc61b0f45b1fba4add84ae86a changes the existing review-now tool to an 80-second bounded timeout, returns structured conflict/uncertain outcome with one read-only status reconciliation, never replays inference. Existing annotation readback does not prove it was produced by this invocation. No revision or pending-effect gate relaxed.
- Existing session_status now exposes review exchange IDs, current approval phase and connection requirements without requiring the user to copy IDs/URLs, without including the prompt or creating an approval. Existing owner grant and fetch/submit/confirm gates unchanged. The known linked worker has a preserved pending preview; automatic creation/attachment of an independent ChatGPT conversation is not supported. No verified client URL metadata for an unlinked chat is available here. Owner permission readback owner_write_via_mcp=false; no local-UI bypass or owner approval fabricated.
- Guard candidate 2ba29f84026a4d49aaa1c1a0b02a9585 rev34; focused new test test_supervisor_review_transport.py 4/4 passed in 3.20s, receipt c62cc2c3d52a60905bccd560bb61c078052c7d5ffaf619f64c6b7932618eb2c3. Update 6af8e82bfab846c7acf8f319f771a0de ACTIVE_VERIFIED. Live MCP session_status successfully exposed existing review f53a2ee9ddcd471da1b23b4202a64cbb, revision9, awaiting_owner_approval, manual_url_required=false, independent_chat_creation_supported=false, owner_approval_via_mcp_supported=false, remote_sent=false, continuation_authorized=false. Guard health all true; gateway installed hash matches candidate. No repeat of earlier acceptance fixture or inference, no changes to Yak, Qt, Guard or OwnerBroker. Scoped repair deployed; Stage 6 overall remains IN_PROGRESS. Active-work local semantic review and independent authorized ChatGPT review/delivery remain unverified. A supported independent owner-authentication route and actual conversation identity/session capability are missing, not a test failure to retry.
## 2026-12-07 - Stage 6 local advisory evidence-bound admission correction

- User requested completion of remaining supervisor functionality, without repeating previous acceptance tests. Source c7091508e4e9e75d269f3d0451740375a7771c24: existing local review-now accepts optional exact local_review_basis from supervision status. The token combines the existing evidence basis and persisted non-presentation state; only display/annotation revision drift can be reconciled. New task/action evidence, changed role/profile/provider, pause, uncertain feedback or other material changes reject admission. Existing strict CAS is preserved without the token and for external exchange, and the post-inference evidence check and pending-effect block remain. Inside the local review lock a matching recorded annotation is reused rather than duplicating inference. No change to external owner grants, browser dispatch or completion authority.
- Guard candidate e0c8f40ffb814b70b8cea82664214a32 rev35, mandatory new focused test test_supervisor_review_basis.py 7/7 passed in 14.79s, receipt e1c5046ea325f08e2fb3914d456b177958c68a3372f036d7fdcb10e2c3d3f302. Update 11c59f5653204fe8a833d4dd19f1afd8 ACTIVE_VERIFIED. Live Hub health healthy=true, supervisor_healthy=true, observed_healthy=true. Actual MCP supervision status succeeded after activation and returned local_review_basis=null for the existing external-provider worker, correctly preserving revision9 and its pending review f53a2ee9ddcd471da1b23b4202a64cbb. Focused regression uses a synthetic model response; not live model acceptance. No prior acceptance tests or inference repeated.
- Browser list_tabs returned originating browser context required; actual client conversation URL remains unavailable in this chat. Existing external worker is linked and its preview remains awaiting owner approval. No supported independent ChatGPT session creation or remote owner authentication route was available: previous owner_permission_status owner_write_via_mcp=false, current session capabilities forbid independent creation/delivery. A new independently authenticated owner-confirmation path and supported client conversation identity/session mechanism are necessary to fulfill the original no-local-UI requirement; no changes to Guard, OwnerBroker, Qt, MellowYak, no owner bypass, no remote send or synthetic receipt. Stage 6 remains IN_PROGRESS/BLOCKED on these capabilities and live active-work model/delivery acceptance. Do not recreate existing fixtures or discard the prepared review merely to repeat checks.
### Remote owner authentication and independent reviewer — 2026-12-07
- Source: 923e55b0b1a7b3e6756d106bd19959a90c9dba65 (feature/supervisor-v2). Guard candidate c36158a47edc4fff9b88a5da644d2ab6 rev36; focused integration 3/3 passed in 3.64s; receipt SHA256 ff324a1416c974875fe1184af0dc8b356837d24b1d57edaa3a520fc086353f2f.
- Hub update 57035a6d72b84c4c85de81effd177381 ACTIVE_VERIFIED; live health healthy=true, supervisor_healthy=true, observed_healthy=true. Existing worker session rev9 retains awaiting_owner_approval preview; live capabilities can_create_session=true, independent_chat_creation_transport=existing_browser_via_mcp, manual_url_required=false for linked worker. No real remote session, send, or owner approval observed.
- Native protected owner candidate compiled; isolated native regression passed (RFC6238, enrollment, exact binding, replay, rate limit, revocation). Unsigned bundle E:\AI\candidates\supervisor-remote-owner-20261207\MellowOwnerBroker-unsigned-native-source.zip SHA256 0bd77aa527a997cb032d297e2cc52efc0a8e59ecbd76b7ae1b95ce3ce5ff7d4e. Native broker NOT installed/enrolled. Existing protected installer requires genuine owner approval; bundle manifest FRESH_ON_TARGET, clean-PC verification NOT_TESTED. Do not replace current protected policy/SID or assume safe in-place upgrade. Owner-approved upgrade preserving existing state and one-time enrollment required. No self-approval.
- Acceptance: synthetic integration and live Hub deployment passed; real browser reviewer creation, owner verification, review return and owner confirmation remain unverified. Stage 6 WAITING_OWNER_INSTALLATION; not complete.
## 2026-12-07 - Stage 6 owner QR enrollment

- `feature/supervisor-v2` source commit `ec83c1b` adds an in-memory QR form to the existing elevated OwnerControl enrollment path. The QR payload uses standard TOTP settings (SHA1, 6 digits, 30 seconds). The local generator is QRCoder 1.3.5 (MIT) embedded into OwnerControl; no QR network request or extra installed DLL is required.
- The exact .NET Framework build produced the QR window from a dummy key; no real setup secret was logged. Owner upgrade package SHA-256 `a169c626b0207634d0509708af4d6762eb8a4c48ab76f53df88081d94bd3c93c` was installed through the existing owner-confirmed upgrade path. All three installed binary hashes matched the package, `MellowOwnerBroker` is running under LocalSystem, and rollback `C:\ProgramData\MellowOwnerBroker\upgrade-a169c626b020` exists.
- A fresh OwnerControl enrollment window displayed the QR. User phone scan and a real one-time approval are still pending. Previous exposed setup key was rotated on opening the new QR. Do not mark remote review or Stage 6 complete until the owner actually enrolls, approves the exact share and confirm operations, and the independent reviewer exchange is observed.
- The owner reported scanning the QR, but the public approval POST returned `Invalid origin or request`. Browser developer evidence showed `Origin: null`, `Sec-Fetch-Site: same-origin` on the outgoing in-app request; direct local and public probes showed the relay changed the provenance seen by the gateway. Hub owner-client pin update `baf2cadca53246c9ac6b88f6ba799668` and signed owner form update `214ca05216ec4e94a0086dc77a0fd209` both reached `ACTIVE_VERIFIED`. The latter reused the exact Candidate 43 and receipt after one Guard rollback caused by a transient vanished PID; no tests were repeated.
- Focused Guard gate for the owner pin passed 5/5 and for the signed form passed 1/1. A public malformed form POST now returns 400 `Invalid request`, instead of the previous 403 origin rejection; this confirms the deployed gateway reaches form validation through the public domain without consuming an OTP. A real owner approval remains pending; the prior ticket expired.

## 2026-12-07 - Stage 6 exact reviewer send recovery

- The owner completed a real `share_review` approval for review `f53a2ee9ddcd471da1b23b4202a64cbb`; the protected ticket was consumed and the connector binding matched. The first `reviewer-send` reserved a delivery but returned `SubmissionBlocked` before `on_submission`. Bridge persisted `outbound_stage=preparing`; the exact reviewer conversation had no new user message and an empty composer. No evidence packet or advisory reply was observed.
- `supervisor_reviewer_delivery.py` now records the send failure reason/stage and permits `reviewer-collect` to mark a preparation as `verified_not_sent` only after reconnecting to one exact reviewer URL, comparing the pending packet with current evidence, checking the original baseline for new messages, and confirming an empty idle composer. It retains the failed reservation in `review_delivery_history`; it does not send or replay. The protected owner approval has expired, so a fresh exact approval is required for a later send.
- Guard Candidates 44 through 47 passed their required focused 5/5 gate. Final update `ccb87e3a958c46f79c0bd4e83b9435ab` is `ACTIVE_VERIFIED` and the installed file hash matches the source. Live `reviewer-collect` currently refuses with `Exact reviewer tab not ready; no replay`: MellowCodex's embedded browser stays at `Loading chat…` for the exact reviewer URL even after one same-URL navigation. Its composer is shown in the viewport, but Bridge connection reports `ready=false`. No further send, second owner request, or completion claim was made. Stage 6 remains IN_PROGRESS. Next: restore the existing reviewer page to a fully loaded state, collect `verified_not_sent`, obtain a new exact owner share approval, then perform one live send/collect/confirm flow and the remaining acceptance checks.

### Live continuation after browser recovery

- The owner restored the exact reviewer chat. Candidate 48 added recovery of an exact owned draft: it checks the full pending packet, baseline user messages and an idle exact target before clearing the draft and recording `verified_not_sent`. Update `7006a41262a74819b459ed24bdec153e` reached `ACTIVE_VERIFIED`; a real `reviewer-collect` returned revision 17 and `verified_not_sent=true`.
- The owner approved two subsequent exact `share_review` tickets. Both `reviewer-send` attempts stopped before a send receipt. Candidate 49 limited viewport reconnect to attachment sends; Candidate 50 compared draft content while ignoring editor-only whitespace. Their required Guard gates passed 57/57 each and updates `b444aef491c248d8b27f8c7a400c7107` and `5be769f75df044b185aaafc893caeae2` reached `ACTIVE_VERIFIED`.
- Latest live attempt ended with `ConnectTimeout`, `outbound_stage=preparing`, and `review_delivery=send_uncertain` at revision 27. The reviewer viewport showed the evidence packet as an unsent draft and no new user message, but the embedded browser target ID changed again; `reviewer-collect` refused on the stale target and the exact new tab was still loading. No delivery or reviewer reply is claimed. Stage 6 remains IN_PROGRESS. Preserve the reservation until the exact current tab loads and `reviewer-collect` records a verified no-send or real receipt; do not resend while uncertain.

### Embedded browser reload and duplicate-tab correction

- The owner observed repeated loading and excess ChatGPT tabs. Source inspection found that `ChatGPTBridge.read()` reselected the tab on every read, `Browser.select_tab()` could automatically reload an unavailable renderer, and reconnect could create a replacement tab for an absent saved URL. The focused correction reuses an already-bound live page, fails closed on renderer unavailability instead of reloading, and requires explicit opening of a missing saved conversation instead of creating a duplicate. Existing tests that expected automatic replacement tabs were updated to the new behavior.
- Guard Candidate 52 passed its required `test_chatgpt_bridge.py` gate, 57/57, and update `b6ffb5e4b8004bc8a27ea4025e488958` reached `ACTIVE_VERIFIED`. One live `reviewer-collect` after deployment still returned `Exact reviewer tab not ready; no replay`; no send was retried and no tab was opened. Stage 6 remains IN_PROGRESS pending a loaded exact reviewer tab, reconciliation of the uncertain send, and the remaining authorized review cycle.

### Qt minimize and temporary blank-page correction

- The owner's screenshot showed the reviewer page loading with the footer explicitly reporting JavaScript disabled. Source inspection found that the visible-tab blank-frame timer could replace `QWebEnginePage` and reload the same URL with JavaScript disabled after two white frames; restoring a minimized window can trigger this on a temporarily blank renderer. The automatic replacement was removed from `BrowserView.check_render`; it now preserves the page and reports that loading continues.
- Guard Candidate 53 passed its required focused gate, 3/3, and update `266840ea847b4713b66c3af31d294a2a` reached `ACTIVE_VERIFIED`. The prior desktop process started before activation, so it was closed through the application's `quit` IPC and reopened using `desktop_open`. The active desktop PID 24588 started after activation and the installed `browser_view.py` hash matches the candidate. This verifies loading of the new source after restart, not a completed live reviewer delivery. Stage 6 remains IN_PROGRESS; do not resend while the prior review delivery is uncertain.

### Stage 6 live independent reviewer receipt and exact owner confirmation

- The existing reviewer conversation visibly contained one user evidence packet and one JSON review reply with the expected review ID and context digest. The earlier local `ConnectTimeout` therefore did not establish a failed send. Candidate 54 reconciled the exact observed user message without replay, passed the required focused 5/5 gate, and Guard update `319b97b558b64433af2c0152aede0ec8` reached `ACTIVE_VERIFIED`.
- The remote reply arrived after the original share grant expired. Candidate 55 permits staging only an exact browser-observed receipt after that expiry; separate `confirm_review` owner approval remains mandatory. It also permits re-observation of a recorded but previously unaccepted reply. Its required focused gate passed 5/5, and Guard update `3f3ab92d88d84f2d802762fbdc7bab5a` reached `ACTIVE_VERIFIED`.
- Live `reviewer-collect` recorded submission `dbc475027c4f436f872e1d03c508098a` from reply `0f0df611-3d66-45ee-9014-792d27953126`, classification `incomplete`. The owner independently approved exact `confirm_review` ticket `3ad2bf41a7159e865f8f7da4ecb8eda02e91d7e11d036e99937eda21cd387276`. Hub status then showed `semantic_review.source=approved_mcp_handoff`, advisory only, with no execution authorization.
- The distinct second read-only command returned `STAGE6_FINAL_STEP2 VALIDATION.md ## 2026-12-07 — Windows service ownership preflight` with exit code 0. Supervisor status advanced to `done`, `verified_steps=[step-1,step-2]`, `missing_criteria=[]`. One malformed shell-quoted command failed before reading and was cancelled; it did not satisfy a criterion. No remote message was replayed.
- This establishes the real remote reviewer exchange and the two-step fixture. The separate requirement for a live local-model review while an execution task is active remains unverified; Stage 6 is not marked fully accepted.
- A separate read-only active command was attempted for that remaining condition in local chat `fd7d19a8ec5e49f0b61cc47a88140ce8`. The command returned the expected heading with exit code 0 and was reviewed as done. The supervisor was registered only after the bounded command reached `waiting_review`; no inference overlapped its running interval. This does not satisfy active-work local-review acceptance. No duplicate inference was invoked. A future attempt must register supervision before dispatching the active command and observe the model review while its action is running.


## 2026-12-07 - Stage 6 final active local review attempt

- Scoped correction `62410c2f1b04eecf5003e1e16e184bc86234b201`: explicit tool-free local advisory may observe a genuinely live running executor with one pending action per active job. Pending effects remain unverified; runtime classification is forced blocked, next step empty, no execution/continuation/remote authority. Stale or ended jobs and changed evidence reject admission or result; automatic review and all existing owner/dispatch fences unchanged. Guard candidate `88c9ed2e3afd44e98fdd89155ec10196` rev56; focused `test_supervisor_active_local_observation.py` 3/3 passed in 9.05s, receipt `94e5da85d24f26b1536a44418d766568cb8867e748c74ff11936507d1cc65045`; update `59ce4fcba4dd4a0187c85825220c0af7` ACTIVE_VERIFIED at 18:17:31.795 UTC; Hub health all true. Tests use synthetic model response, not live acceptance.
- Registered local supervisor `c24077858bb933076006d3dd36a0f0d8` rev21 BEFORE dispatch, anchor `66e40150ee994d9d8876b91395cabacc`, request `09335107f8654d6bba3599bf28dafe5f`, one step exact command binding, loops/implementation, automatic feedback/review false. Exactly one fresh read task `c18c96dce07041f4bc654143fc71a47e`, action `8792e369dee34724bb20cab203fa6e6b`. Created 18:18:41.420097 UTC; running 18:18:41.498807; action start 18:18:41.662098; observed pending/running 18:18:58.302445 UTC. Command read the first line of docs/EXECUTION_SUPERVISOR.md after a bounded 110s observation window. No write or remote operation.
- First real execution_supervisor_review_now requested rev24 with task running; returned revision_conflict, current rev25, semantic_review=null, retry_performed=false. A fresh status observed rev25, same basis `5b76db3932f9fc09f7d0b2617e08ac4e2f13f90db2228496c26589970236bbeb`, task still running; explicit second call returned revision_conflict at rev25 and no annotation. Post-call status rev27 showed waiting_review. No review ID or recorded_at/model evidence exists; actual inference overlap cannot be claimed. Existing client advertises only expected_revision although deployed source accepts optional expected_basis. Exact conflict cause of second request not proven; bounded log query task `6d09e9e93e5545faaf257cace04cc217` returned no matching lines. No further retry or read fixture.
- Real read returned `# Execution Supervisor - 0.31.0` with exit 0, truncated=false, waiting_review at 18:20:43.248874 UTC. Director reviewed actual result, task done rev5 at 18:21:51.638938 UTC. Supervisor done rev30, verified_steps=[step-1], missing_criteria=[], semantic_review=null. Read completion PASSED; last live local model acceptance NOT PASSED. No remote delivery, continuation or owner change. Existing independent reviewer acceptance preserved. Stage 6 remains IN_PROGRESS, not DONE. Remaining requirement: successful current local semantic annotation recorded while a real task is running; resolve observed revision conflicts via supported refreshed tool schema/current basis and sufficient observation window, not by discarding stale-result fences. Do not repeat passed conditions.
## 2026-12-07 - Stage 6 DONE: live local review during active work

- Diagnosis of the two previous review-now calls for task c18c96dce07041f4bc654143fc71a47e: revisions 24 and 25 respectively, both omitted expected_basis in the actual MCP arguments. Both preceding status reads returned the same local_review_basis 5b76db3932f9fc09f7d0b2617e08ac4e2f13f90db2228496c26589970236bbeb. First response revision_conflict/current revision25; second revision_conflict/current revision25; neither saved an annotation. The precise second downstream cause was not established; no retroactive inference claim. Installed gateway already declared expected_basis, but the external connector advertised only the two-argument cached schema.
- Source fix 0c426258ce09d0e8af6dc3e1783fb8f29a0aa0f4: legacy MCP callers bind to the exact unexpired basis actually returned to the same authenticated connector/chat/requested revision. Explicit expected_basis remains supported; missing, expired, ambiguous or unmatched observations retain strict revision checks. No fresh-basis substitution, retry, changes to Hub admission or external strict CAS, authority, pause or effect fences. Review admission metadata and downstream conflict reason are returned. Guard candidate 48dd82e72b9a407d8c2d0c7609ea773a rev57, focused gate 8/8 passed in 2.34s, receipt 73ca78a11f02f7a0485ec25eea2bfbccef40fbc94f804fa593bb9d8e706052c7. Update b8cff4979b3849729d0bac7f0972f60f ACTIVE_VERIFIED at 18:31:25.327718 UTC. Initial activation returned error with PREPARED, no activation claim; live old hashes and idle SelfDevelop observed, same approved request activated successfully, no tests repeated. Post-deploy Hub health all true.
- Single live acceptance: local supervisor f1f7742f9e8d714e1addcd20c5945b1c registered at revision31, observed monitoring rev33 before dispatch. Task 7e255fca8ef04b42b50a37197eb3f294 created 18:32:51.282536 UTC, running 18:32:51.372536 UTC, exact pending action ad6ef4d3af0b4b1baf2921ed3813ada2 observed running 18:33:08.483283 UTC. One explicit execution_supervisor_review_now invoked at observed revision34 with gateway-projected expected_basis 23f261aa386af2a3dfeb60dbf3c48ebdf80d313aa38b5b1391d584c1ae127c6b, basis_source=observed_status. Real local qwen3.5:4b inference began 18:33:30.111752 UTC and saved semantic_review at 18:33:49.570807 UTC (19.459s), supervisor revision36. Context digest 2c1bc20fead26c873838441dfee15f18a44fcaa0b6382949b9963f1536e5e743, evidence basis fe064533b89c003d02b09b3fdc0a7903d499eaf28b9e97f611089046e61bc456. This local record has no separately allocated review_id; identify it by context digest, supervisor and recorded time.
- Actual model explanation identified running unverified step and pending acceptance criterion. Saved annotation active_work_observation=true, active_task_ids=[7e255fca8ef04b42b50a37197eb3f294], active_action_ids=[ad6ef4d3af0b4b1baf2921ed3813ada2], advisory_only=true, execution_authorized=false, continuation_authorized=false, remote_sent=false, next_step_id empty. Immediate independent MCP status readback confirmed current=true, same stored annotation, supervisor working, task running, two mandatory criteria still missing, no feedback receipt. Subsequent running observation at 18:35:09.692445 UTC confirms inference completed well before task end. Automatic review and feedback false.
- The single read returned "# Execution Supervisor - 0.31.0" with exit_code=0/truncated=false; waiting_review at 18:35:34.151178 UTC; director confirmed actual read result and task done rev5 at 18:35:54.491921 UTC. Final supervisor done rev40, enabled=false, verified_steps=[step-1], missing_criteria=[], feedback receipt null; same semantic_review retained as historical current=false after task completion (correct stale-evidence semantics). No additional read fixture, no repeated inference, no remote sends or permission changes.
- Stage 6 DONE: remaining live local-model acceptance PASSED, linked to the actual running task/action. Prior independent remote reviewer/owner acceptance remains established in preceding entries. This closes Stage 6 only; no claim of unrelated release acceptance, fresh-install or other product functionality. No change to MellowYak, Qt, Guard policy, OwnerBroker or historical evidence. Customer acceptance of the overall product remains separate.
## 2026-12-07 — Normal MCP exact-command correction and supervisor guidance

- Root cause: `task_request_changes` requeued a one-action `direct_command` task without recording replacement command arguments. `next_command` correctly observed the original action and returned the old receipt. This was an API workflow mismatch, not executor queue failure.
- Added `direct_command_correct` for all normal MCP exact-command tasks. It requires the same chat owner, current task revision, explicit new command and request ID, and no pending action. The old action remains in history. Generic `request_changes` now refuses exact commands with the correct route; the supervisor presents that route from recorded task evidence while blocked.
- Focused local checks: 10 passed, 7 deselected (normal direct recovery, correction and supervisor guidance). Guard Candidate 58 passed its required gate, 6/6. Update `acaa1f5ccd5546bc952618e65d36fb5a` entered `RECOVERY_REQUIRED`: Hub and MCP listeners responded, but Guard's 2-second supervisor-owned Hub HTTP readiness check did not pass; rollback restored original source, and its health check also failed. No live correction or Yak change is claimed. Next: resolve the Guard readiness/provenance failure through authorized maintenance, recover or activate the prepared update, then correct task `93f30baa7a8f47059f9f668432366b69` with the installed Python and verify a new action ID.
- 2026-12-07: Global exact-command correction and blocked-task evidence guidance are committed on `feature/supervisor-v2` (`672498f`, `ef492b8`). Guard protected release `0.1.1-a0f89b3812af6d96` is installed, with owned-listener checks retained and a longer Hub readiness window. Hub port 8876 was not listening at last check; Guard update `acaa1f5ccd5546bc952618e65d36fb5a` remains `RECOVERY_REQUIRED`. The same recovery request returned the existing failure record. The source correction is not active and no live correction of task `93f30baa7a8f47059f9f668432366b69` has occurred. Next: restore the owned Hub via Guard's authorized service path, reconcile this update, activate the code, then verify one corrected action ID. MCP-only ChatGPT sessions cannot be forced into a new turn by a local advisory; remote feedback still requires its existing authorization and bound browser route.
- 2026-12-07 follow-up: Guard release `0.1.1-a0f89b3812af6d96` was running elevated after handover. Its Hub and MCP children rejected administrator startup by design. The official Guard stop script ran with Windows owner approval; its official start script then ran under the ordinary user with Windows PowerShell 5.1. Guard reported the Hub owned and healthy. The previously tested Candidate 58 was re-prepared and approved without another build/test; update `6ff799cf3a674681bfc52364399acbf6` reached `ACTIVE_VERIFIED`. This deploys the generic direct-command correction from `672498f`. The later supervisor evidence additions in `ef492b8` and `dc917a7` are committed but are not included in Candidate 58 and are not yet active. No claim is made that automatic browser feedback was added or that the earlier blocked task was corrected.
- 2026-12-07 supervisor feedback follow-up: Connected the existing independent `supervisor_tick` to `reserve_feedback`, the bound browser `send`, and `delivery`, only when `automatic_feedback` is explicitly enabled and the original continuation packet, exact URL/chat binding, idle turn, empty composer, and shared-lane fences all hold. Unknown send outcomes remain fenced; no replay. Focused local test 2/2; Guard Candidate `7ca333e74c10417e81622df1b41532d5` revision 59 passed its required focused gate 27/27; update `4081a3026a19499499856f5e6ae18cbc` reached `ACTIVE_VERIFIED`. The existing supervisor `f49dc61683ea9c3d38c1f97cd5fd53dd` has no verified ChatGPT URL, so live delivery to that supervisor was not attempted or claimed. This deploy does not turn status-only consent into continuation authorization and does not change the Yak task's `waiting_review` state.

## 2026-12-07 — Explicit autonomous Handoff dispatch lane

- Source commit `760aa0b` closes the dispatch gap: periodic observation now sends only when the supervisor state is explicitly `handoff_mode=autonomous`, which is set by the user-confirmed `execution_supervisor_enable_autonomous_handoff` MCP route. Legacy/manual supervision remains advisory-only and never dispatches; disabling supervision returns the state to manual and revokes automatic delivery. The route creates/reuses the existing reviewer through the browser bridge and does not grant execution, continuation, owner or permission authority.
- Focused local verification passed `18/18`, including manual no-dispatch, one autonomous dispatch and duplicate prevention. No full suite or unrelated test run was performed.
- Guard Candidate `6e39aa7f7ede49d3ab37205214d9672b`, revision `61`, passed the required `test_supervisor_service.py` gate `16/16`; receipt `cc51a71b183d6827a9aab88b8c40585a312302f6f7f414921bc68854cfb96597`. Update `9498cc4992ab4e9390230c2d675fec30` is `ACTIVE_VERIFIED` with manifest `a635d1fa2ad7ba1ddcb2f1c99ae38d930cdc106c7a0cbf2c99a39ac3233068c8`.
- Post-activation Guard health is green (`healthy`, `supervisor_healthy`, `observed_healthy` all true), and the six installed source hashes match Candidate 61. This completes the code/deployment change; actual use still requires the ChatGPT MCP caller to invoke the new route after the user explicitly asks for autonomous Handoff, with the existing signed-in browser bridge available.

### RC17 integration - 2026-12-08
- Isolated feature worktree base f1d6ef2, existing 15-file source integration; diff check passed after whitespace cleanup.
- Task 4c42f3faad9f46cfa91d1fc6af25879e: action 8b2d31928ece4517ae420e6899770731: 22 passed, 3 failed (old status fixtures omitted generating). Action 55ed14f7aaea4a2db8d5bace6fc4ed79: affected status suite 9 passed in 5.61s, including unknown generation rejection.
- Task 7f876ad6b4904a46a9588db7b1a7bd1a, action 5ffea8a95f0a4be9ad87ca64ba2d57db: final report and exact independent receipt cases 2 passed in 3.42s. Synthetic isolated receipt records only; no actual owner approval or browser send.
- Guard candidate 6465bb1950694abd9ae00e2f4c278d87 revision 63, exact eight-file manifest 4b8534c772538904fceb82513035257f3ec41b4cff227393de8839a4924fadc4, gate test_supervisor_stage5_monitoring.py: 10 passed in 24.19s, verified=true, exit=0, no timeout or source mutation. Receipt 5d493b1a05684edc7fa1756a63ade0911be5a7134858579f48fff6ce949c492f. Guard update 4babac05cf814a45be4e053227fbf1ed ACTIVE_VERIFIED, installed hub/__init__.py exact SHA f76dad8670bcc5e610383e54e7d79c27c3777126f7ab8b6355430c316dfed698, version 0.32.0rc17. Owned/started PIDs 7684,12908; healthy, supervisor_healthy, observed_healthy all true. Guard applied six runtime modules and two fixture files only; equivalent existing UI/reviewer sources retained. No additional development test rerun. Live new independent final review acceptance not run, unattended new status and share routes remain constrained by explicit owner authorization. No claim of production completion.

### RC18 ? Stage 1 linked-chat activity

Observation-only worker/reviewer activity for exact linked open pages on the existing connected browser; separate local task status and remote generation status. No selection, navigation or send authority. Missing or ambiguous pages are unknown. Focused monitor suite: 11 passed; deployment and live two-chat observation not yet verified.


### RC18 deployment (2026-12-08)
- Source: a515d984b1843c45be92bbce80c9d90378139a1f (feature/supervisor-v2).
- Guard update 5603eed6614342f0b6a1f1a74eb349f1: ACTIVE_VERIFIED; candidate 5e1997f0188e46a0b0e0577a7e5f7c70 revision 64; 11 tests passed; installed version 0.32.0rc18 and exact version-file hash confirmed; Hub and supervisor observed healthy.
- Focused worker projection test passed; live two-chat observation/customer acceptance not yet verified. No new dispatch permission.

### RC19 ? Stage 2 reporting integration

Read-only report intake from exact linked unselected MCP workers, existing task/plan/reply identity and persisted duplicate advisory prevention. Missing-report readiness uses independent idle-turn observations and local idle threshold. Status-only sending retains the existing explicit owner-confirmed route; no unattended send or continuation authority added. Pending status receipt collection retains existing selected-tab path. Focused monitoring/status tests: 21 passed; full live two-chat acceptance deferred to final integration.


### RC19 deployment checkpoint (2026-12-08)
- Source d7884888be7f280ccd94ae6dbf4d5a84f8a93d33; Guard update 707c4142b9e441308c3269cdd158ee1c ACTIVE_VERIFIED; candidate bcd28747e2df4288aaa10b4b83d83995 revision 65.
- Source 21/21 focused tests; Guard gate 12/12, exit 0; installed version 0.32.0rc19 verified; Hub and supervisor healthy.
- Independent ordinary report intake and missing-report readiness deployed. Status-only request remains explicit owner-confirmed; unattended status dispatch not implemented or verified. Existing selected-tab status receipt collection remains. Full live two-chat acceptance deferred to final integration.

### RC20 ? Stage 2 bounded automatic status requests

The authenticated local owner may explicitly enable or revoke a dedicated status-only grant for the current exact MCP objective. The existing monitor connects status_due to the existing bound-worker send lane, rechecking exact idle turn, local activity, task identity, budget and duplicate receipt/attempt fences. No automatic continuation authority, automatic tab navigation or live grant activation. EN/HE/RU UI controls use the existing locale catalog. 23 focused monitoring/status tests passed. Full live two-chat acceptance remains deferred.


### RC20 deployment checkpoint (2026-12-08)
- Source a81ef2106b715522d1c2442756f057c6a5aa631c; Guard f551dfb657414a2396689d3cf1c3895a ACTIVE_VERIFIED; candidate baadff7337284b0a853397e0731240d1 revision 66.
- Source 23/23 focused tests; Guard gate 11/11 exit 0; installed 0.32.0rc20 verified; Hub and supervisor healthy.
- Stage 2 development/deployment: bounded status-only requests after dedicated local owner opt-in, existing exact bound worker send lane, no continuation authority. No live grant activated. Full two-chat live acceptance deferred to final integration. No automatic tab navigation.

### RC21 ? Stage 3 approved evidence delivery

The existing supervisor monitor schedules delivery of the exact independently protected-owner-approved evidence packet. Fresh exact idle worker and reviewer observations and current report/packet identity are required; the existing sender rechecks the approval, reserves the delivery and observes the receipt. Only an already-open uniquely matched reviewer tab can be selected automatically, never a new tab or unrelated context. Unapproved, stale, expired, busy, blocked or uncertain deliveries remain unsent. Separate protected exact-packet share approval remains required; no new grant or execution authority. EN/HE/RU workflow distinguishes a prepared preview from an approved packet waiting for delivery. Focused source tests 18/18; final live two-chat acceptance deferred.


### RC21 deployment checkpoint (2026-12-08)
- Source a1d7af30436cd0e90b304f0cbf53fb3881c57da4; Guard f00635eac1144fe4be531ef013fe24b1 ACTIVE_VERIFIED; candidate 09743a326a1b413badca6e2d5065ba3f revision 67.
- Source 18 focused tests; Guard gate 6/6 exit 0; installed 0.32.0rc21 exact hash verified; Hub and supervisor healthy.
- Stage 3: scheduled delivery of exact independently protected-owner-approved reviewer evidence, fresh idle observations, exact existing recipient tab, existing receipt and duplicate prevention. Separate exact-packet share approval remains mandatory. No live grant or message; final live two-chat acceptance deferred.

### RC22 ? Stage 4 task lifecycle

Current worker reports must match the independently observed exact idle turn. Busy, blocked, newer or inconsistent observations prevent premature completion; pending review/effects prevent new feedback. Verified completion uses the existing deterministic verifier and required independent review gate, records exact terminal identity in the supervisor document and exposes it via the existing advisory readback. Stop, owner approval and existing continuation authority remain unchanged. Initial focused run 38/39 passed; inconsistent synthetic same-turn ID fixture corrected to assert rejection and matched acceptance; affected monitoring suite 14/14 passed. No live acceptance or new remote grants.


### RC22 deployment checkpoint (2026-12-08)
- Source 31ff9788b6fa5e40af221d7cb5600081f2925e55; Guard e98011f5bc304fdbbd7a865b2b2de754 ACTIVE_VERIFIED; candidate f420c4c12fd14db689c47026eb475b64 revision 68.
- Initial focused run 38/39; inconsistent synthetic report identity corrected with explicit negative assertion; affected monitoring 14/14 passed. Mandatory Guard gate 14/14 exit 0; installed 0.32.0rc22 exact hash verified; Hub and supervisor healthy.
- Stage 4 development/deployment: existing lifecycle fences independent activity and newer/mismatched reports, persists verified completion identity, retains existing evidence, review, authorization and stop gates. No new dispatch authority or live grants. Full two-chat live acceptance remains deferred.

### RC23 - Stage 5 product integration

Existing workspace presents independent worker/reviewer browser and MCP activity, distinct review delivery receipt and reply, verified steps, missing criteria and current-objective terminal evidence. List projection excludes packet contents, credentials and stale plan delivery. Existing UI actions conservatively reflect active and blocked states; server-side authority and consent unchanged. 37 localized keys in EN/HE/RU and embedded catalog parity. Initial focused run 17/18; PowerShell Unicode transport defect corrected in source and all three browser language fixtures passed; 15 monitoring tests previously passed unchanged. No live grants or messages. Final live two-chat acceptance remains Stage 6.


### RC23 deployment checkpoint (2026-12-08)
- Source 48efbceea73210fe176a564881b4e2e39ac6ce5e; Guard 3cc0759ebb4e439f94bd18e439adb9c2 ACTIVE_VERIFIED; candidate 08ea4ccc36fc492c9d4d17c321e4ebd7 revision 69.
- Source 15 monitoring tests passed; corrected Unicode translations and all 3 language browser fixtures passed. Guard exact candidate UI gate 3/3 exit 0. Installed 0.32.0rc23 version and UI script SHA256 match published source; Hub and supervisor healthy.
- Stage 5 product integration delivered: existing workspace presents worker/reviewer activity, distinct delivery and reply, verified steps, missing criteria and completion evidence; 37 localized keys per language. Existing permissions unchanged. No live two-chat exchange tested; final acceptance remains Stage 6.

### RC24 - final integration report fence

Explicit remote-feedback supervision requires the first exact worker report before terminal verification; stale reverse binding cannot qualify. Local-only evidence verification remains supported. Focused source tests: 41/41 passed, task 87961969824e4c958364baa93c2c7774, action db81e70a58fc45739eab0280812295c6, exit 0. Current integration chat has no saved conversation URL, session not_configured, and independent owner verifier reports owner_verified=false. Live two-chat acceptance of the December 8 extension has NOT_RUN status; no status grant, protected share approval, real receipt or reviewer reply fabricated. Existing selected exact bound send lane and owner gates remain unchanged. This is a release candidate, not final 0.32.0 acceptance.


### RC24 final integration checkpoint (2026-12-08)
- Source 513f73a37d24abb6625761b853207d7e253c1d38; Guard f8dfe1a94e3a4176bac4e86d75645f90 ACTIVE_VERIFIED; candidate fb5515c3d2b84753b9ece6a8cca85b45 revision 70.
- 41/41 focused source tests, 16/16 Guard gate exit 0. Installed 0.32.0rc24 exact version SHA256 verified; Hub and supervisor healthy.
- Final integration correction: explicit remote-feedback worker requires first exact report before completion; reciprocal binding checked; local-only evidence completion preserved.
- Mandatory live two-chat acceptance NOT_RUN: current integration chat d249ac0320ea4be9a006717ef7e24c2c connection status no_saved_url, session not_configured, protected owner verifier owner_verified=false. Browser connector reports originating browser context required. No valid live target, status grant, protected share approval or real reviewer receipt for the new objective. No historical supervisor reopened; no substitute synthetic acceptance. Next: owner links a fresh bounded read-only worker through normal browser/MCP connection, authorizes status-only scope and exact evidence sharing/confirmation through existing UI, then one real end-to-end acceptance. Final 0.32.0 version and overall DONE remain gated on that evidence; RC24 remains candidate.

### Stage 7 - Reviewer selection (0.32.0rc25)

Automatic reviewer creation before worker linking, saved reviewer selection and exact URL/local-ID attachment reuse the existing reviewer session, browser bridge, and MCP/API routes. Existing reciprocal worker identity and protected owner approval remain required for evidence delivery. Localized workspace supports English, Hebrew, and Russian. Focused source verification: 27 passed (37.25s), including isolated browser fixtures; no live remote reviewer exchange or customer acceptance claimed.

### Stage 7 RC25 deployment

- Source: `bc5fa3655ab9cc14e45cb77ad6518c31608ca492`.
- Backend Guard update `61e0463947984f3f9e88cf1e1594bd23` (8 files): ACTIVE_VERIFIED.
- Workspace Guard update `3783c3a2a09a4068a11e06b4f07ee87b` (7 files): ACTIVE_VERIFIED.
- Both scoped updates are from the same published source. Guard limits required two activations. Runtime RC25 version included in the second update.
- Prior source and mandatory Guard tests passed before the final activation; no additional tests requested or run. Live two-chat customer acceptance remains outstanding.
- Explicit reviewer creation, saved reviewer selection, URL/ID attachment and persistent identity linkage implemented. Automatic identity recognition requires actual client-supplied conversation URL or URL-bearing key. Owner approval gates retained.

### Stage 8 — RC26 reviewer binding repair (2026-12-08)

- Source commit `3a3728e895c62e2fb7a216bc11bed654bd077c7b`: save the bootstrap receipt before resolving the final URL and reconcile only the original recorded browser instance/target and exact bootstrap receipt. Existing reciprocal identity and owner approval requirements remain in place.
- Guard candidate `46f262b865564c5b81f40f87ba76a6e7`, revision 73; mandatory deployment gate 8/8 passed. Update `48c5db5f7b54461f95777e70bd2c88e1` returned `ACTIVE_VERIFIED` on activation. No additional optional test suite was run.
- The existing live reviewer observation subsequently returned `INVALID_ARGUMENT`; the saved reviewer remained `connection_attention`, with no URL, and the worker URL remained missing. No duplicate reviewer or new message was created. Subsequent Hub round trips and shared health probe could not be verified; the existing repair route also returned `INVALID_ARGUMENT`. This is not evidence of successful live recovery. Live acceptance remains open.

### Stage 8 — RC27/RC28 deployment and durable association (2026-12-08)

- RC27 source `304875707890ece012fc6af81a52530b77ad592e`, Guard update `c5a79796e4e5486ba78dfc9c27367b2c` ACTIVE_VERIFIED. Persist exact submitted-message URL transition and retain original reviewer recovery.
- RC28 source `ffc4dc9e9dbe2316289be96a2a94532e2d2fcf9d`, candidate `d4de6d4179ab4ab589b7e7a55a37a819`, revision 76, mandatory Guard gate 8/8, update `98e518f3dd3547d08d660f283cf97f94` ACTIVE_VERIFIED. Source branch published after activation. Hub healthy, supervisor and observed health true.
- Live existing supervisor `55aea9f980e4e46d325139e978b7bb49`, revision 38: reviewer session ID and exact reciprocal reviewer URL now persisted in supervisor record; remote_session_created=true. This closes the durable association defect without creating a duplicate or resending the bootstrap.
- Live observation timed out; reviewer_session_observed=false, worker_chat_url=null, remote_sent=false. Full two-chat exchange remains blocked on actual worker identity and live reviewer observation, followed by the existing protected owner approval. No fabricated receipts, permission changes, or optional tests. Customer acceptance remains open.

### Stage 8 — RC29 dual identity routes

- Source `711ac87e51094b9cd3e975a051c3e87431acf34c`: seven runtime files implement identity-only JSON parsing, candidate projection through existing MCP correspondence, reviewer bootstrap identity request with legacy compatibility, comparison with exact reciprocal browser receipt, and CDP locator inventory independent of individual renderer readiness.
- Guard candidate `20ce01c2f5934056aeb3c7cf95c8ebf6`, revision 77, required existing gate 8/8 passed. No optional tests run.
- Guard update `8359078a64ff47f980e135402f390fc8`: activation failed because updated Hub services did not become healthy; rollback and subsequent supported recovery failed health checks. Final state RECOVERY_REQUIRED. Installed source version readback returned RC28; Hub health unverified/false. RC29 is published as development source only, not as an active verified deployment. Live two-chat acceptance remains open. No permission changes or bypasses.

### Stage 8 — RC29 successful deployment after local restart (2026-12-09)

- The owner restarted MellowCodex; authenticated MCP-to-Hub round trip and owned service health recovered. All seven installed files matched the exact RC28 rollback baseline. The original failed update `8359078a64ff47f980e135402f390fc8` remains a historical RECOVERY_REQUIRED record; no journal or permission changes were made.
- Guard admitted a fresh preparation of the unchanged tested RC29 candidate `20ce01c2f5934056aeb3c7cf95c8ebf6`, revision 77, with its original verified receipt. New update `99c50c991ecb444ab8a8b61d5a5e6dcb` returned `ACTIVE_VERIFIED` after activation. The source is `711ac87e51094b9cd3e975a051c3e87431acf34c`. No additional optional tests or code changes.
- Live two-chat acceptance is not established by successful deployment. Model-reported identity is a candidate only, and protected owner sharing authorization remains independent.

### Stage 9 — RC30 embedded browser lifecycle deployment (2026-12-09)

- Source `916a1fc5cbdb435cd1e1d63e1e68a9d5eb781585`: independent exact linked-target DOM observation, native background tab creation with target receipt, explicit display and guarded reload via existing MCP operations, renderer-independent tab closure inventory. Existing owner policy and protected reviewer delivery remain unchanged.
- Guard candidate `f845f013a41e480b941e0aeca5293736`, revision 78. Mandatory existing reviewer gate 8/8 passed. Update `a6a1451cfca044b18a2b3398c34dd186` returned ACTIVE_VERIFIED. All seven runtime source files installed; source branch published after activation.
- Guard activation verifies Hub services, not the version loaded in an already-running desktop process. Native background-open IPC requires the updated desktop runtime. No optional tests or live two-chat acceptance were run. Existing user authentication, task scope, and exact owner-sharing authorization still apply. Do not infer successful live exchange from source deployment.

### Stage 10 — RC31 reciprocal identity exchange deployment (2026-12-09)

- Source `ac8832b35d5b37092af1dc73aeb087be7eb953b6`: current paired identity projected from existing reciprocal records in MCP sync/create/observe/status; exact explicitly authorized worker-connect operation using the existing internal browser; new inspected previews can include both identities, while existing preview/approval contracts remain unchanged; reload verification by document generation; runtime version exposed in sync.
- Initial candidate `0dc2bbf8ffe8410a9fe27baa775c9995` failed two existing preview compatibility assertions. Corrected candidate `4701c4d0e88f4405a114e72e6689405f` revision 80 passed mandatory reviewer gate 8/8. No optional tests. Guard update `92467d5dce17430394f4ad37ef5609ba` returned ACTIVE_VERIFIED. All seven runtime files deployed and source branch published after activation.
- External clients without actual conversation metadata still require the real worker URL. Identity exchange is not a send or owner approval. Exact protected share/confirm gates, unresolved-action boundaries and no-replay safeguards remain. Live two-chat delivery and reload acceptance are not established by deployment alone. Local repository metadata/docs outside the runtime deployment scope may still lag GitHub; sync reports runtime version directly.

### Stage 10 — RC32 recipient-bound MCP-only transport (2026-12-09)

- Source `4ced433676a6d348430cf1e4beae84bf7f6b0ab1` extends the existing owner-approved preview/fetch/submit/confirm exchange, with distinct same-project registered local MCP IDs, a private short-lived invitation, and recipient provenance. URLs are not required by the new MCP recipient binding. The browser-backed protected owner workflow remains separate. No automatic dispatch or continuation.
- Guard candidate `4d7386c23ef0463c9f32a2b93d50d687`, revision 81, mandatory targeted gate `test_supervisor_remote_owner_reviewer.py`: 9 passed, including the new no-URL recipient, exact invitation, wrong-recipient rejection and duplicate submission checks. Guard update `8da8c7fafd4244c68ce204d0e4c971e2` returned ACTIVE_VERIFIED; eleven files installed and branch published after activation.
- The local identity check validates saved MCP records, not a remote account or conversation. The owner must inspect and approve each exact packet, privately transfer the invitation to the selected reviewer, and inspect/confirm the returned advisory. A connector with a cached tool schema may need refresh. Live two-chat exchange and UI acceptance were not run; no automatic wakeup or browser action is implied.

### Stage 11 — RC33 partial foundation deployment (2026-12-09)

- Source `6e74802828249b7e86a73585ae0aed1d85ebfb7a` persists bounded reviewer intent against the original request and task/plan, adds preview-digest binding, and records explicit recipient-capability ACKs for the existing RC32 owner-approved route. A received reply, owner-confirmed reply and worker ACK remain distinct. Session/workspace API projections expose the actual workflow and missing capabilities. No remote-account proof, dispatch or execution follows from an ACK.
- Guard candidate `0a58aa829735438ea63e54d662a2234b`, revision 82, targeted mandatory gate `test_supervisor_remote_owner_reviewer.py`: 11 passed. Guard update `2753a41e89bd4e98af408500227b8848` returned ACTIVE_VERIFIED. Eight files installed; branch published after activation.
- Stage 11 requirements: (1) intent and stable operation ID implemented, no provider-side reservation started; (2) per-conversation identity unavailable on current grant-only connector; (3) addressed reviewer creation/wakeup not implemented by RC33; (4) manual invitation delivery/ACK and return states implemented, automatic two-sided inbox and worker ACK outstanding; (5) existing approval and stop boundaries retained, automatic continuation not implemented; (6) session/workspace server projection implemented, dedicated GUI rendering/i18n and live GUI readback outstanding.
- Final goal for subsequent development: one original human request, a supported authenticated per-conversation provider adapter, one independent reviewer, exact approved evidence delivery, genuine response and separate recipient receipts, and continuation only within the user-authorized task with cancellation/stop respected. No new protected approval may be inferred from a model boolean. Without a valid scoped receipt or addressed turn capability, report the blocker. Live one-message acceptance and two-chat execution have not passed; do not mark Stage 11 DONE.

### RC34 - Existing MCP workflow UI integration (2026-12-09)
- `python -m pytest -q tests/test_supervisor_workspace_ui.py tests/test_supervisor_remote_owner_reviewer.py`: 14 passed in 24.49s. Includes EN/HE/RU browser fixtures; no live two-chat or installed GUI acceptance.
- Guard candidate ac75299b96614c449a95d10579b2a8b1 revision 83: exact published file hashes matched; mandatory multilingual workspace fixture 3/3 passed in 14.63s. Initial invalid test arguments were rejected; corrected filename and deadline used.
- Guard update 69223bf4cde24d98a906f1f73138a6bb ACTIVE_VERIFIED; MCP runtime readback 0.32.0rc34. Source commit 09096b9c2111702c0f9fa81dac50d8dda07e6076.
- Existing UI projection integrated; no live installed GUI inspection or two-chat delivery acceptance. Current connector catalog does not expose the new recipient ACK tool. Authenticated per-conversation context, addressed provider turns, automatic inbox and worker ACK remain outstanding. No authorization change.

### RC35 - confirmed MCP return receipt (2026-12-09)
- Source tests: reviewer/workspace 14 passed, advisory gateway 3 passed. Same-grant observation and wrong-grant rejection verified.
- Refreshed connector exposes external_mcp_ack; RC35 runtime readback confirmed. Guard candidate 37b69c7e10c64f559e69e116b5c4147a revision 84, exact published hashes, mandatory reviewer tests 11/11 in 11.74s. Update 4114fc4d16574d009c64fb8d31830ed1 ACTIVE_VERIFIED. Source e5fbaee498c928382798a69f7f826a3d23b2b978.
- Installed loopback web UI HTTP 200, live supervisor list/session API 200, exact existing QA worker selected and Hebrew MCP panel rendered. Screenshot inspected: E:/AI/artifacts/rc35-installed-mcp-panel.jpg (6878 bytes). Initial row selection timed out; corrected read-only selection succeeded. Separate headless view, not the native desktop window; no real delivery receipt present.
- Still pending: independent per-conversation authenticated context and provider-addressed turn API, separately owner-approved live two-chat exchange, verified worker identity, and native desktop acceptance. Current QA worker lacks URL; current development chat has no configured supervisor. Owner authenticator enrolled but no verified sharing approval. No authorization or provider capability was changed.

### RC36 Simple Supervisor (Stage 12)

Source compileall and 20 focused tests passed. Guard locale and runtime updates ACTIVE_VERIFIED (16 and 17 tests respectively); MCP runtime readback 0.32.0rc36. See SIMPESUPERVIZR.MD for exact IDs, limits and remaining acceptance.

## 2026-12-09T14:31:05+02:00 ? deployment checkpoint: BLOCKED_DEPLOYMENT

Source RC37: 42f3ee85169464615cd0cefa330ebd5bc5fa015e, published and remote HEAD verified. 29 changed files including documentation. Build: compileall passed; focused Stage14 test passed. Exact full Guard candidate revision 88 (11 runtime/test paths), candidate df45380ab58d4c93a13b1002b897426a, 18/18 tests passed in 34.97s, verified receipt ace3e0e8735bd9bbb8e95047382e486bafaa4816454397b7e0c403668bb90201. Prepared update c7490348a2f64293bb4f1b02bae85477, manifest 5594e39e91bf52a7f7d6ac2c38aa5067c04d89f54f8897f441a8218f317bc885, approved=true, not activated.
Initial locale-only candidate rev87 passed 17 tests; activation update 567d40112779466bafd24a68c071ad86 failed health, recovery completed ROLLED_BACK. Guard still reports healthy=false / health_basis=unverified; independent public relay probe HTTP 503 while local Hub/MCP round trip works. Supported relay repair call returned INVALID_ARGUMENT, no repair success observed. Installed hub/__init__.py readback RC36. No further activation while the same health blocker remains. No Guard policy or owner authorization changes.

### Implemented vs verified
- Implemented: exact worker identity/connection, bounded continuation opt-in, idle/remaining detection, delivery/report correlation, arithmetic evidence, localized UI, read-only MCP grant state. Source checks and mandatory fixtures passed; actual end-to-end browser continuation and visual UI not verified.
- Working baseline: RC36 local Hub/MCP responded after rollback. Guard independent health remains unverified.
- Missing: successful RC37 activation and runtime readback; live two-deliverable acceptance with actual owner UI opt-in; no new installer/dependency upgrade requested.
- Security: continuation authorization stays in authenticated owner UI; MCP can inspect state but cannot grant it. Do not bypass or simulate approval.

### Resume exactly here
1. Read Guard status and inspect prepared update c7490348a2f64293bb4f1b02bae85477. Resolve independent health/relay failure through supported service controls, without changing permissions or network configuration.
2. If Guard health is verified and exact approved manifest is still current, activate that existing prepared update once with its recorded approval, then verify ACTIVE_VERIFIED and runtime RC37. Do not rebuild/retest unchanged candidate or replay the rolled-back locale update.
3. Record deployment in VER/14/VERSIONINFO.md, VER/VERSIONINFO.md, VALIDATION, CHANGELOG, README and SIMPESUPERVIZR; commit/push. Complete original live acceptance only with exact worker identity and owner consent; do not claim success without observed delivery/report/stop.
4. Future: improve cross-provider addressed exchange/correlation only when supported and explicitly scoped; no additional numbered stage or schedule approved.

## 2026-12-09T14:36:33+02:00 ? DEVELOPMENT_COMPLETE / deployed RC37

Human restarted Hub. Guard health returned true (supervisor_started). Resumed the existing approved full candidate, without rebuilding or rerunning unchanged tests.
- Source: 42f3ee85169464615cd0cefa330ebd5bc5fa015e.
- Candidate df45380ab58d4c93a13b1002b897426a rev88; mandatory 18/18 passed, receipt ace3e0e8735bd9bbb8e95047382e486bafaa4816454397b7e0c403668bb90201.
- Update c7490348a2f64293bb4f1b02bae85477, manifest 5594e39e91bf52a7f7d6ac2c38aa5067c04d89f54f8897f441a8218f317bc885. Activation stage14-rc37-full-activate-after-restart-20261209 returned ACTIVE_VERIFIED.
- Post-activation Guard: healthy=true, supervisor_healthy=true, observed_healthy=true. Installed hub/__init__.py readback 0.32.0rc37, SHA256 9933b25b95d125c0935ff08d81d48b9724869d6e8af7ea91a41e8b22404e538e. Authenticated MCP round trip independently reported runtime_version=0.32.0rc37.
- Prior deployment blocker resolved; previous rollback retained above as historical evidence. No permission or policy changes. No claim that public relay diagnostic was separately retested.
- Delivered capabilities: exact worker identity and existing connection, owner-scoped continuation, idle/remaining detection, correlated reports/deliveries, arithmetic evidence, EN/HE/RU controls and read-only MCP grant projection. Code/build and mandatory tests complete.
- Customer acceptance pending: live browser/worker two-deliverable continuation and visual UI have not been verified. No new acceptance or extra test run performed. Next action: customer acceptance using exact worker identity and owner consent; repair only if actual defect reported. No further numbered stage authorized.

## Stage 15 RC43 authorization architecture — source verified, owner bootstrap pending (2026-12-09)

- Source commits: 274cfe9d36d4e80d3e986fd8b3437bc5e171e81d and 6e06e068dd63923b1884729082a8dfb467d5b784.
- Focused source gate: 46/46 passed in 44.92s.
- Complete Guard candidate a2bb308cf3f34c5684205f87be8f1163 revision 1: 46/46 passed in 46.85s; syntax preflight, source-integrity verification, non-empty diff and required release manifest confirmed.
- Central OwnerBroker-backed policy separates Owner, Development, Runtime, Automation and Identity. Valid reusable policy is consumed without repeated confirmation; TTL, task scope, revocation, audit and closed action registry remain enforced.
- Simple Supervisor authorization is independent from exact saved-conversation identity validation.
- Installed runtime readback remains 0.32.0rc42. Its old adapter classifies candidate_stage_release and upgrade activation as protected exact Owner operations, so RC43 cannot bootstrap its new Development release policy without the authenticated owner approving this first release.
- Exact pending action: approve candidate_stage_release for candidate a2bb308cf3f34c5684205f87be8f1163 revision 1 in OwnerBroker/MellowCodex, then approve the returned release activation if separately requested. Poll to ACTIVE_VERIFIED and confirm 0.32.0rc43 before Stage 14 live continuation.
- Existing Stage 14 supervisor e3e0e85f3d926d996e301620d3b21959 was preserved; no replacement, guessed identity or browser message was created. Live end-to-end acceptance is not claimed.
- Status: BLOCKED_OWNER_BOOTSTRAP. Source implementation and verification are complete; installation and customer acceptance remain pending.

## Stage 18 follow-up - canonical locator remains blocked

[2026-12-10T13:37:07.905347+02:00] BLOCKED - Stage 18 remaining canonical private URL retrieval. RC46 remains the active verified correlation release; no new runtime code or deployment in this follow-up. Direct MCP remains the only execution path; no additional inference, browser navigation, account changes, permission changes or public sharing in this follow-up. Native Windows ChatGPT Desktop history search was exercised using MellowCodex direct_action and existing physical input preference. Earlier window_act failure is explained by the configured physical mode, not a need to disable owner policy. Two candidate branches shared the older exact phrase. Opened one native result and independently observed the exact latest human message and MellowYAK project in the loaded transcript (task 0223bbf7fae446a295bbd4e60731cd66). This proves native content-based discovery, not canonical URL retrieval. The Chat actions menu has Open on chatgpt.com, but no private copy-link control (task 5634c2fbdb6c4d9eb473f37a2c76a6bd); it was not invoked because the requested acquisition flow excludes browsers. Current documented Ctrl+Alt+L copy-chat-deep-link shortcut was tried with the menu open, then with verified menu closure; clipboard sequence unchanged on both attempts, no locator read or inferred (task fb458b62c733411fb304e7a41e30a09e). Exact-title read-only catalog lookup after opening the verified chat returned zero rows (task ed0926962811490f94018a6c2e763d30); catalog remains stale. Prior native IPC investigation found legacy browser-use transport no handler, modern app-tools transport schema accepted after adaptation but app request failed, and dedicated CLI lacked the native list tool. No usable IPC was proven; no legacy or modern IPC code is present in tracked runtime source. Obsolete dedicated probe config was removed if present after schema and scoped source consumer checks: 61 bytes removed; the four known temporary Python probe paths are absent. The existing ChatGPT/Codex app, shared plugins, and historical dedicated carrier thread are retained unchanged; they are not product dependencies. References: https://learn.chatgpt.com/docs/reference/commands ; https://github.com/johnnykor82/chatbridge ; https://github.com/kajmahal/chatgpt-conversations-mcp ; https://github.com/joon-aca/gpt-history-mcp . Next: a supported client locator source or explicitly approved separate native Open on chatgpt.com fallback is required. Do not implement or advertise unverified transport, use an opaque MCP digest as a conversation ID, publish a shared link, or repeat the rejected IPC calls. Existing same-session mobile correlation and historical supervisor evidence remain verified; no claim of URL recovery, cross-device verification or customer acceptance.

## Stage 18 follow-up - verified canonical locator and MCP readback

[2026-12-10T14:05:57.479478+02:00] COMPLETED - Stage 18 live canonical private locator acquisition and persistence for the current mobile conversation. Native ChatGPT Desktop search previously matched the exact conversation and content. Its Open on chatgpt.com command was authorized and invoked once, but no matching external window was observed. The existing embedded browser home tab did not respond to selection; no automatic reload or replay occurred. Used the existing authenticated external Chrome ChatGPT window through ordinary MellowCodex MCP desktop tools. Located the exact conversation hyperlink in its project sidebar and opened it. Independent window_inspect evidence task f436645807b640889e443da430214c77 shows the original project-route address in the browser address bar, exact document title, prior response and exact latest human message. Stored that observed URL via existing chatgpt_conversation_connection with transport=mcp; connected=false/applies=next_connection is not a live browser connection claim. Subsequent real sync_conversation_message omitted conversation_key, local_chat_id and conversation_url and returned same local chat, metadata_received=true, bound=true, current_request_matched=true, canonical_url_available=true, identity.verified=true, authorization_granted=false, mcp_session_correlated=true. Current branched conversation supervisor session is not_configured. Do not relink the separate previously verified supervisor from another chat or imply this chat has a supervisor. No new supervisor, shared link, chat, permission, model invocation, package or runtime changes. RC46 remains active. The current conversation canonical URL is now recovered and persisted; ordinary MCP requests can retrieve it without browser once bound. Fully automatic first-time acquisition for arbitrary new mobile conversations without a browser or other authorized locator source remains unimplemented/unverified. Cross-device session stability and customer acceptance remain unverified. Do not treat this one-time browser-assisted live evidence as proof of automatic native-only resolver. Private provider/local chat IDs and URL are retained in the local authorized conversation record, not published in Git. Evidence is linked by task ID. Prior failed attempts remain historical evidence. No old IPC adapter or diagnostic carrier was added to product source.

## Stage 18 follow-up - isolated catalog MCP resolver

[2026-12-10T15:28:38.028343+02:00] SANDBOX VERIFIED - local catalog candidate resolution; no production integration or new release.

Independent RC46 acceptance reported initial sync failure before connector refresh. After refresh the actual mcp_identity_probe tool became available, and two keyless sync calls correlated the same new local chat. Original provider URL absent from incoming MCP metadata. The user clarified that the current chat is a new branch, not an old-session continuity failure. Research: https://github.com/joon-aca/gpt-history-mcp (MIT; isolated source clone HEAD 60e5aa38b18370c3a8c8b374ca81f4116f679c1b; reviewed catalog.ts and paths.ts blob hashes matched clone). It exposes offline title lookup and separate authenticated undocumented HTTP calls. Only the read-only local catalog idea was implemented; no upstream dependency install, token/auth-file access, network conversation request, or upstream execution. Other reviewed alternatives require browser sessions, export data, or Codex agent/native calls and were not installed. Live desktop catalog codex.db contained 524 ChatGPT entries, 140 eligible project IDs. The previously independently observed provider ID matched exactly (task ad4bf9ecf0c345f5be296543ff4448fc); stale codex-dev.db was not used. A direct SHA-256 comparison against the opaque session fingerprint yielded zero matches; four focused probe self-tests passed (task 6b1c48e2bc1141488ba975813857e228). Existing native MCP desktop actions found one ChatGPT search result with an exact current user phrase (task ef6aa9dbbea74fd386096546abed215a). Opening the result independently exposed exact title, project, and freshly generated current-turn commentary (task 41c3b4e0d0c8454ea6296033a99b01e0). Standalone Python MCP server using existing SDK 2.3.0, stdio initialize/list_tools/call_tool, known prior title positive control, absent title negative control, and unique current title lookup passed (task 0017766de75344edb82b8f0502f186a3). Two initial SDK v1 compatibility failures were corrected only in sandbox. Evidence-driven client resolved current ID without current ID or URL inputs and produced derived project/direct URLs from the actual catalog ID, exact native result and known project route pattern; three negative evidence controls passed (task 1312c67a140c4279a6bd28161f682218). No Codex CLI, inference, browser, credential retrieval, live binding or runtime edit. Native UI steps are orchestrated by the ChatGPT model using existing MCP tools; this is not a single autonomous production tool. Exact provider URL was derived rather than directly observed, and link navigation was intentionally not tested. Current-chat native content evidence is strong but title-based catalog correspondence is not cryptographic proof. Customer URL confirmation pending. Sandbox root E:\AI\artifacts\stage18-url-resolver-sandbox-20261210; owner stage 18. Measured source clone 135597 bytes; script and result assets 14655 bytes. Assets: resolver_probe.py (3472 bytes), result.json (390 bytes), catalog_mcp.py (1936 bytes), mcp_client.py (2928 bytes), mcp_result.json (868 bytes), native_evidence.json (633 bytes), resolve_from_evidence.py (3402 bytes), resolver_evidence_result.json (1026 bytes). Retain isolated source clone, scripts and result records until acceptance/integration decision; no global installs or shared dependencies changed. Keep private IDs and transcript evidence local; Git records only task references. Next: customer verifies derived URL matches this exact conversation, then separately authorize/perform integration of an evidence-driven resolver in existing RC46 mechanisms; fail closed on ambiguous or stale catalog rows, missing native search, missing project or content mismatch. Preserve already verified session correlation. No automatic canonical URL feature or independent new-chat acceptance is claimed.

## RC47 deployment receipt

[2026-12-10T15:56:34.669180+02:00] RC47 ACTIVE_VERIFIED ? update 5a833febf94946d58b98697291363eb0; source a7d52ac450a714c52c284875c355c17e8e6cc2c4; production-target candidate a5ee27820e3a4918992755c32871a264 revision 2. 12/12 tests passed in 12.83 seconds, source_changed empty; evidence test-1f0c8e611738470bab541da39c711e80.json. Six exact source/test files match installed candidate hashes and published source. Activation requested once, MCP disconnected with INVALID_ARGUMENT during transition, durable journal STARTING then ACTIVE_VERIFIED. Actual safe_mode_status and authenticated mcp_identity_probe confirmed RC47 and Production active. Full system health listed all services operational, no active tasks. Returned chat to normal and restored feature-worktree binding. Current connector tool catalog still cached: mcp_conversation_locator_test not yet exposed in this chat; user refresh required. Current-session native/catalog evidence previously passed in feature source, but the newly registered tool has not yet been invoked through live refreshed connector. Independent fresh-chat acceptance pending. Derived URL is not a directly observed canonical URL; no binding or authority granted. No dependency, permission or desktop-app changes. No Codex CLI or browser required for the diagnostic test; native ChatGPT app and synced local catalog are prerequisites.
