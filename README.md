## 0.32.0rc47 - Stage 18 locator diagnostic (2026-12-10)

## Native SSH Manager ? 0.33.0rc1 development candidate
Manage locally approved SSH servers through the native desktop and 15 MCP tools. Password/private-key enrollment is local, Windows user DPAPI protects credentials at rest, and the existing task-runner gate remains in force. No SSH-specific broker, extra coding agent, or external relay dependency. See [SSH Manager](docs/SSH_MANAGER.md). Source validated on the isolated feature branch; production activation remains separate.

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

MellowCodex now separates Owner, Development, Runtime, Automation and Identity authority through one OwnerBroker-backed capability policy. A policy configured in the protected owner control path can be reused without repeated prompts. Simple Supervisor uses the Automation domain but still binds only an exact observed conversation; identity never grants execution. Self-development can reuse Development authority, while protected install/elevation and policy changes remain owner-controlled.

See `VER/15/VERSIONINFO.md` for current implementation, deployment and acceptance evidence.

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

## 0.32.0rc17 - Supervisor V2 reporting preview

The existing Supervisor workspace now correlates worker reports with current task evidence and observed message receipts, prepares a local review preview, and collects an already authorized bound reviewer reply. Explicit autonomous ChatGPT handoff waits for the independently observed and owner-confirmed final review. The existing status-only request and evidence-sharing approval routes remain required. Unattended new status requests and review disclosure are not authorized by a generic handoff setting. RC17 installed through Guard update 4babac05cf814a45be4e053227fbf1ed (ACTIVE_VERIFIED); exact staged gate passed 10 tests, installed version 0.32.0rc17 and Hub/MCP health verified. New live two-chat acceptance remains outstanding.

## 0.32.0rc16 - Supervisor V2 development preview

Stage 6 includes `execution_supervisor_session_status`, `execution_supervisor_provision` and `execution_supervisor_review_now` adapters, installed by Guard update `ab26106a5d5b4413bf84b4bce2b62b8f`. They report the actual saved worker connection and provider capabilities, reuse existing objectives, and select the existing bounded review path. ChatGPT reviewer session creation and automatic remote delivery are not available through these adapters. Newly installed MCP tools may require the normal client connector refresh before discovery.

The Stage 6 update adds an independent local AI review lane for evidence collected during active work and makes its current structured annotation available in the existing MCP advisory pull. Guard update `a238517a42774119a2fa503e74edb667` installed it with `ACTIVE_VERIFIED`. It does not authorize browser delivery, resume paused tasks, or create a separate ordinary ChatGPT conversation.

Guard's owner-installed product scope can authorize future ordinary source files under `hub/` and `tests/`, and future `test_*.py` targets, without adding each filename to its protected configuration. The scope is installed by the Guard owner route; MCP callers cannot widen it. Paths outside the product roots, protected Guard runtime paths, linked paths and unsafe names remain rejected. Candidate hashes, independent test execution, semantic approval, service handover and rollback remain required. An existing Guard release retains its exact-file policy until the owner activates a release with this scope.

This feature-branch preview consolidates the tested local and ChatGPT advisory review changes without claiming the final 0.32.0 release. Manual separate-chat review and optional user-approved OpenAI API review are distinct from an automated connection to a second ChatGPT conversation. See docs/EXECUTION_SUPERVISOR.md for limitations. Preview source publication is not runtime activation.

Stage 4.4 exposes `execution_supervisor_authorized_status` as a read-only MCP response for an authenticated connector with current owner pairing to the exact saved conversation. It reports recorded status within the calling turn. It never sends a browser message or starts a new turn. The 2026-12-07 Guard update was activated and a live MCP call succeeded after plugin refresh; the source supervision was paused, so that call returned no advisory body.

## 0.31.0 - Execution Supervisor and self-deployment infrastructure - 2026-12-05

This source release consolidates the installed 0.30.0 Execution Supervisor and the subsequently activated self-deployment infrastructure. The version metadata is 0.31.0; running processes still report the previously loaded version until the normal deployment/restart. Source publication is not runtime activation.

- Execution Supervisor: draft and edit a structured plan, register acceptance criteria, track recorded progress and documentation, and review evidence through the shared GUI and MCP tools. Optional local automatic review is off by default. External feedback requires explicit authorization, exact conversation binding and a fresh voluntary continuation signal; ordinary ambiguous replies, refusals and approval requests do not trigger automatic continuation.
- SelfDevelop: the control-plane updater classifies code, new files, version, configuration, dependency and component changes. Version-only metadata changes do not require rebuilding dependencies. Actual dependency changes require a separately prepared pinned Python environment and owner-authorized interpreter selection.
- Guard: versioned release preparation, journaled owner handover, ordinary-user service startup, and explicit backup/rollback workflows. The staged Guard handover and detached Hub source activation were verified live. The installed owner interpreter-selection path has not yet been exercised with a real dependency change.
- Evidence: the feedback candidate passed 210 focused tests; the control-plane suite passed 12 focused tests using a simulated service/interpreter for the environment branch. Live Hub and Guard handover evidence and authenticated MellowCodex MCP round trips are documented in VALIDATION.md. Real dependency migration and post-start rollback remain unverified. The Relay status diagnostic may remain unverified despite working MCP connectivity.

See [Execution Supervisor](docs/EXECUTION_SUPERVISOR.md) and [validation evidence](VALIDATION.md). The remaining product work is focused live acceptance of the feedback mechanism and any necessary targeted fixes, not a rebuild of the deployment infrastructure.

## 0.30.0 - Execution Supervisor - 2026-12-05 (historical release)

Installed through the independent control-plane updater on 2026-12-05; update 09a5b5b76a5742bb95c2a88117dcad56 reached ACTIVE_VERIFIED and Hub/MCP Gateway returned HTTP 200. The existing supervisor, plan repository and feedback bridge are connected to the same persisted objective. The user can draft an editable V2 plan using the configured local model, register concrete acceptance criteria, and see recorded progress, pending documentation and review annotations through the GUI or MCP.

Open the execution-supervision dialog, choose the original request and task anchor, review a proposed plan, then explicitly register it. Existing MCP tools expose status, draft, start, review and configure. The independent automatic_review option (off by default) permits bounded local, tool-free annotations after changed local evidence; the normal external feedback permission remains separate. The monitor does not resume an ordinary, ambiguous or refused external reply. A fresh, bound, voluntary continuation signal is still required for any existing automatic external feedback. See docs/EXECUTION_SUPERVISOR.md for settings and limits.

Historical source-delivery note: the feedback candidate was subsequently published and activated; external feedback continuation acceptance remains open.

## Verified cross-chat Handoff — 2026-12-04

Native task ownership can now transfer between chats through MCP. Read [the mandatory Handoff protocol](docs/CROSS_CHAT_HANDOFF.md) for preparation, acceptance and continuation. This supersedes older project-specific adapter instructions below. Runtime fixes are published in 24012ae and bad74bf; native Hub transfer and direct_action receipts are verified through the external MCP connector. External ownership registries require a trusted compatible adapter, not an automatic product-specific integration.

## 0.29.1 — registered external Handoff backends — 2026-12-04

The `task_handoff_prepare`, `task_handoff_accept`, and `task_handoff_cancel` MCP tools accept the name of a server-registered ownership adapter. The API validates that name and rejects unregistered backends. A trusted adapter must be registered in the running Hub process with `register_ownership_adapter`; this release does not install an adapter for a particular external project. The existing task and file ownership checks remain in force.

## 0.28.0 — domain-connected MCP and task recovery — 2026-12-02

Source release: pyproject.toml and hub.__version__ are both 0.28.0. This release includes the accumulated approved source changes, task recovery fixes, service lifecycle handling, diagnostics, and regression coverage. Full suite: 1,362 passed in 285.08 seconds with pytest -q --tb=short; no failures.

Both ChatGPT MCP connections were freshly acknowledged over the new domain: MellowCodex at https://server.mellowyak.com/mcp and MellowGuard at https://server.mellowyak.com/guard/mcp. OAuth was accepted at each connector's last call, and both external round trips were verified. DNS/network inspection and forwarded HTTP returned operational evidence. The overall local health summary remains unverified because the separate authenticated Guard supervisor probe returned an MCPError ExceptionGroup and SSH-authentication evidence is stale; neither establishes an outage. The model is intentionally unloaded.

The installed Hub package interpreter reported version 0.28.0. This Git publication updates source only; it does not restart or deploy services.


## 0.27.0 - Verified running source snapshot (2026-11-14)

Published the complete current MellowCodex application source tree (not merely one recent patch), source tests, bundled skills, pinned dependency lock and portable SHA256-verified external-tools downloader. Included adaptive bounded context reservation (16K input/output configuration), deterministic SelfDevelop required-tool completion, one-call owner-gated Skill Shop install/run and native safe computer shutdown routing. Deployed live updates `3a28f7a1c4d741a581b7bcd2dd12e0c8` and `f42e6a76caf34c118f2ef64c62249459` were `ACTIVE_VERIFIED`; four real owner-approved skill runs and three isolated install benchmarks passed. The 2026-11-14 16:49 post-boot report showed all ten local services operational and both external MCP paths acknowledged, **but Guard supervisor_healthy=false**. Detailed timings, testing and portability limits: [release notes](docs/RELEASE-NOTES-0.27.0-2026-11-14.md) and [install guide](docs/INSTALL-REPRODUCIBLE-0.27.0.md). External Guard binaries, owner credentials, model weights and local machine state are not distributed. A clean-machine install has not been independently tested.

## 0.27.0 - Unified system health status - 2026-11-13
Status retry and independent public health route hardening (2026-11-13): Full system status retries a transient backend timeout/transport failure at most once without restarting services. If still blocked, the diagnostic error is reported and every untested service is unverified, never automatically failed. A public /health HTTP 503 is retained as diagnostic degradation even when live authenticated MCP works. For full status in a connected ChatGPT conversation, use the MCP system_health_check tool; independent Guard.status() requires service_id='hub' or update_id. See docs/SYSTEM-HEALTH-STATUS.md.


Write "status", "סטטוס" or "статус" in the local chat to obtain one fresh read-only full service report, without loading a local model. The same underlying check is used in the native Health panel and authenticated MCP system_health_check (also service_health_status). Shows per-component timestamps, evidence and fault diagnostics, including explicit distinction between a probe failure and a real outage. An actual MCP round-trip proves that connection path, not separately every SSH authentication method. See docs/SYSTEM-HEALTH-STATUS.md.
## Unreleased — deterministic file-reference handoff — 2026-11-12

`list_files` returns task-scoped `ref` identifiers for exact observed entries. `read_file` accepts either the original `path` or the observed `ref`, never both. References resolve to the original canonical path before workspace and owner-policy checks. Cross-task, stale, missing, ambiguous and directory references fail closed. Legacy path usage and Windows permissions are unchanged. This feature is currently staged in an isolated candidate and is NOT deployed.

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

# MellowCodex 0.24.0 - browser task evidence and recovery

## Native SSH Manager - 0.33.0rc5

Native SSH over MCP is deployed and live-verified on an owner-approved external server: password authentication, persistent connection and remote commands (`hostname`, `whoami`, exit 0). Chat-directed enrollment, server metadata management, local credential replacement, host-key probes and SFTP are implemented. The focused SSH suite passed 43/43. Full live MCP-to-desktop edit acceptance remains pending. See [SSH Manager](docs/SSH_MANAGER.md) and [Stage 19 release notes](VER/19/VERSIONINFO.md).

Released 2026-11-11. Installed through the independent SelfDevelop/Guard supervisor; latest update e80ff041a85246eba94738e37458860d is ACTIVE_VERIFIED.

The internal Qt browser is controlled through Playwright/CDP. The local agent receives current DOM headings, exact control labels, enabled/checked state, page identity and matching screenshots when available. OCR supplements the DOM; an incoherent image is not presented as current input evidence. Browser tools are disclosed progressively without changing permissions.

Give the browser a goal in ordinary chat. For corrections, open **Task guidance** on its browser/desktop task card; this uses the same revision-checked task guidance backend as MCP. Mirroring conversation text alone is not an execution instruction. Guidance stored, included in inference, acted on and accepted are separate states.

The agent chooses intermediate actions. Typed action outcomes and durable action history prevent uncertain clicks from being blindly replayed, and completion requires fresh evidence bound to the requested entity. Repeated unchanged reads/rejected assessments are bounded. Unicode URLs are matched without treating encoded reserved separators as equivalent; replacing the desktop invalidates old tab/observation identities.

Verified: one complete disposable multi-step setup without external guidance; one assisted final-stage recovery; individual public-page reading in Hebrew, English and Russian. This is not a promise of human-level performance on every site. A combined multi-site task stalled, and RBC caused a native GUI hang requiring a bounded operator recovery. Real OAuth renewal, CAPTCHA handling and universal automatic GUI recovery are not certified. No new dependencies, model/context changes, credential changes or database migrations.

See [browser operation, evidence and rollback](docs/BROWSER-AUTONOMY.md) and [measured validation](VALIDATION.md).

## 0.23.0 ? 2026-11-11
Added MCP resume_task and cancel_task with chat binding and revision checks, using existing task control. Added delete_task_preview and delete_task: explicitly removes a terminal task from chat history only, preserving task audit, artifacts, files and memory. Not secure erasure. Active/uncertain tasks are blocked; cancelled tasks cannot resume. Existing stop_task retained.
Validation: four targeted tests passed; Guard update 446d93a303bf4f9db56fae17070a370d ACTIVE_VERIFIED; installed registered MCP handlers previewed actual cancelled task and rejected cancelled resume, stale cancel and unconfirmed deletion. No user task deleted. Successful execution of a resumed browser/OAuth task remains unverified. Refresh connector tools to discover newly advertised names. UI retains existing resume/cancel; deletion currently available through MCP/backend only.

# MellowCodex 0.22.1

Projects and conversations are ordered by latest activity. Sidebar lists have more space. Reload the interface to load updated static assets.

# MellowCodex 0.22.0 — Safe power and Windows startup

Settings > General now contains **Start with Windows**, **Safely shut down computer** and **Safely restart computer**. The same controls are available in the independent Health & Services window and newly opened Tools/tray menus. The setting currently reads enabled and was verified against the owned current-user Windows task.

Power requests inspect impact and stop only supported owned services through existing lifecycle managers, including Ember Video, Hub, MCP/Guard, SSH and Ollama. Busy work or failed stop verification blocks the Windows request. No forced Windows app closure. Ordinary chat/MCP uses the same backend and existing authorization.

Installed version 0.22.0 and UI/backend parity are verified. Physical shutdown/reboot/logon and generation-model selection of the new tools remain unverified; no machine reboot was performed during this release. Reopen an existing shell later to load updated native menus; the offline desktop shortcut works immediately.

See [power controls](docs/SAFE-COMPUTER-POWER.md), [validation](VALIDATION.md) and [version history](CHANGELOG.md).

## Previous release overview

# MellowCodex 0.21.0 — Health & Recovery

A native recovery panel with separate service, network, SSH, connector OAuth and external MCP evidence. Open **Mellow Health and Services** on the desktop, or the top health indicator / Tools / tray in a newly opened shell. It remains usable when MCP or Hub is down.

Each supported service has Inspect / Start / Stop / Restart / Repair. Global controls include Check all, Repair all, Restart MCP transports, Start all, Stop all and a scoped Reset that preserves application data, credentials, permissions and owner-stop markers. No network configuration changes are automatic.

Deployed and verified through the existing Guard supervisor. Actual MCP stop/start, offline Windows UI, duplicate-request handling and data preservation passed. Guard authentication survived the controlled restart. A machine/router reboot was not performed; the earlier network/OAuth incident cause remains unproven. The already running desktop/browser was preserved; open the standalone shortcut immediately or reopen the shell later to load its updated native menus.

See [service controls](docs/MCP-SERVICE-CONTROL.md), [validation](VALIDATION.md), and [version history](CHANGELOG.md) for evidence, limitations and rollback. No dependencies added.

## Earlier release documentation

## Health and service rescue (Hub 0.19.0)

The native top health indicator, Tools > Health and Services, tray menu and offline desktop shortcut open the same local panel. It works without Hub or MCP. The panel and MCP service_health tools submit durable actions to the existing reconcile-services.ps1 manager, with per-service selection, shared locks and intentional-stop markers.

Process presence, verified accepting PID, API response, owned SSH tunnel and remote MCP round-trip evidence are separate. Remote evidence expires after two minutes; use connection_challenge then connection_ack only after actually receiving the nonce through MCP. A local port is never remote proof. OAuth renewal must be done through the MellowCodex connection in ChatGPT when required; reconnect does not bypass consent.

Close window hides the shell. Stop MCP leaves Hub, conversation/tasks, Ollama and the desktop running. Stop all requires task-impact confirmation and uses existing graceful shutdown; the rescue window and protected OwnerBroker stay available. OwnerBroker changes still use existing Owner Control/UAC. Model, recovery-task and shell-specific settings remain in their dedicated controls. No network/credential/permission changes are automated.

Intentional MCP/all/service stop markers persist across reboot. Scheduled Reconcile honors them. Explicit Start/Restart clears the relevant markers, starts dependencies and resumes recovery. Start all clears the global all-stop marker; Start MCP alone does not undo a prior all-services recovery pause. Explicit actions wait up to 30 seconds for the existing manager lock; scheduled recovery remains nonblocking and retries on its existing one-minute schedule. Failed/interrupted jobs are visible and are never replayed automatically.

Native UI/deployment and controlled stop/reconnect validation are recorded separately in VALIDATION.md; no reboot claim is implied.

## Named browser elements (Hub 0.18.1)

Use Select element in the internal browser, give the preview an optional unique name, then Save element and select more. Each saved element/region gets a permanent automatic number. The Elements toolbar opens the shared list: rename, select multiple entries and attach references to the current draft. Saving or attaching never sends a task automatically.

In local chat use explicit references such as 'element 1', '#2', the Hebrew equivalent, or the exact saved name in a natural-language instruction. The task receives saved DOM/CSS context and screenshot references automatically. Numbers are global across this local installation and persist across chats/restarts; renaming preserves the number. Unknown explicit numbers and duplicate names are rejected. Limits: 500 saved entries, 80-character names, eight references per request, and five total model images. Reference-only draft handoff does not consume attachment slots.

MCP browser_selections lists entries or resolves the same natural-language references; browser_selection_rename updates names with immediate readback. Existing ChatGPT connections need tool discovery refreshed before these new tools appear. Registered adapters were tested against the live service; external ChatGPT invocation after discovery refresh remains unverified. The registry is stored in browser-selections.sqlite3 under the existing state directory; PNG/JSON remain in the existing file library.

Saved elements are snapshots, not permanent live DOM identities. Re-observe the current page before acting, especially after navigation or layout changes. Arbitrary-site, iframe and closed-shadow-root compatibility is not guaranteed. No renderer, owner policy or package change is included.

## Browser element annotations (Hub 0.18.1)

In the internal browser toolbar, choose Select element. Hover to highlight, click an element or drag a visible region; Escape cancels. The click is intercepted instead of activating the page control. A native preview shows the cropped screenshot and bounded element DOM/computed CSS. Enter an instruction and choose Attach to conversation draft. Two local library files (PNG and JSON) and the instruction are added to the existing draft, preserving other attachments up to the five-file limit. Press Send in the conversation when ready; picking/attaching never starts a task automatically.

The saved JSON includes page URL without query/fragment, title, element tag and selected attributes/text, computed CSS, viewport/scroll coordinates, rectangle, target ID and screenshot file ID. Form values and arbitrary attributes are omitted. Screenshots can contain visible page content; inspect the preview before attaching. Region metadata describes the drag-start element, not every element inside the rectangle. Cross-origin iframe internals and closed shadow roots are not inspected; this is not source-code or framework-component mapping. Only the visible viewport is captured.

MCP browser_annotations lists recent saved selection files; use get_file with the returned IDs. This is the same library used by the conversation attachment pipeline, not separate state. Existing connector sessions may need tool discovery refreshed. No new persistent setting or renderer change is introduced.

## Skill Shops icons (Hub 0.18.1)

Each installed skill has a colorful purpose-specific SVG icon. Damaged question-mark titles and categories are repaired for display without editing installed package manifests, code or hashes.

Use Change icon on a skill card to select PNG, JPEG, WebP, GIF, ICO or static SVG (up to 512 KB); Original icon restores the built-in icon. Raster images are stored as a thumbnail PNG, up to 256 pixels; animated inputs use their first frame. SVG supports static shapes, groups and gradients; scripts, event handlers, style elements and external resources are rejected. Icons render as images, never injected SVG markup. Preferences are stored separately in state/skill-icons.sqlite3 and survive reloads. This is display customization and does not install or execute skill code.

MCP skill_icon_settings uses the same validation and storage: name identifies the installed skill, data_uri sets a base64 image, reset=true restores the default, and omitting both reads the saved value. Responses include icon_image, custom, active and restart_required=false. UI changes appear immediately; changes made through MCP appear on catalog refresh. Existing ChatGPT connector sessions may need a tool-list refresh to discover the newly added tool. Catalog responses retain the built-in icon key and expose optional icon_image.

## Modal scrolling performance

Dialog backdrops retain their shaded overlay without backdrop blur, including Settings, AI connectors and task status. Actual Qt software-renderer scroll callbacks improved from about 5 to 31 per second in the bounded comparison; this is not a physical monitor refresh measurement or proof that intermittent artifacts are fixed.

## UI refresh performance (Hub 0.18.1)

Unchanged project/chat lists retain their DOM nodes across background polling. Collapsed activity logs update only their summary; detailed logs render when opened. Task polling and background execution continue.

The Windows OpenGL trial was reported faster but still produced artifacts. It has been replaced for the current process with a software-rendering trial using the optimized UI and unblurred modal backdrops. This is not a persisted application preference or proven fix for intermittent physical display corruption. No new setting was added. Runtime API version metadata loads at the next normal service restart; source-only metadata updates do not require an extra restart.

## Skill Shops lifecycle (Hub 0.18.1)

Open Skill Shops with a selected conversation. Local packages under scripts/skills containing tool.py and test_tool.py can be previewed, installed, updated and removed. Confirmation shows the exact plan digest and current-user Python execution permissions. The protected OwnerBroker enforces the existing Full/Ask/Safe policy; this does not grant new permissions. Tests run before atomic activation; failed updates keep the previous version. Removal moves packages to quarantine, and research100 packages are protected. Source hashes and syntax checks are integrity checks, not a malware sandbox. Remote ZIP marketplaces are not supported.

## Service recovery — source version 0.18.1

Run `register-service-recovery.ps1` once to install current-user logon and one-minute background recovery. `start.ps1` also invokes `reconcile-services.ps1` with Windows PowerShell 5.1. Missing Ollama, Hub, MCP gateway, installed Guard and owned SSH relay are restored without stopping existing work. Runtime status is in `E:\AI\state\service-reconcile.json`. Repeated launches are serialized. Live nonresponsive processes are reported rather than forcibly terminated. Recovery runs while logged in, including a locked session; actual locked-session and reboot acceptance remain untested. This is not pre-login desktop automation.

`enable-broker-startup.ps1` requires native Windows administrator approval once to configure the existing broker service Automatic and start it. It does not change owner policy or disable UAC. No new user-configurable application setting was added.

<!-- SelfDevelop isolated candidate, 2026-11-08 -->
The isolated SelfDevelop candidate fixes `correct()` non-string `command` validation before `.strip()` while preserving shell, blank, length and timeout guards. A new regression test checks `None`, `123` and `True` raise `ValueError` without task mutation. Three focused test modules passed (21 passed in 8.20s). Candidate only; no production activation, MCP reconnection or autonomous development acceptance is implied.

Activity home: choose דף הבית in the sidebar for current/recent tasks. Counts explicitly cover the eight tasks returned by the activity API, not lifetime totals. The header status button remains available above chat scrolling; full stages, controls and technical event logs open in a dialog. A pulsing blue indicator represents fresh queued/running/verifying state, not proof of progress. Stale updates stop the pulse.

<!-- MCP correspondence update, 2026-11-07 -->
Direct MCP project reads now require the linked chat_id and record start/result/error correspondence. sync_conversation_message mirrors the actual user request and visible assistant reply, creating one chat using a retained conversation_key. The provider must call it: MCP cannot automatically see unsent ChatGPT messages or infer external conversation identity. Existing connectors need refreshed tool schemas after the next service restart.

## Conversation activity display (in development)

Task cards display execution state, current operation/wait and elapsed phase time. A rotating indicator means a running/queued/verifying task has recent status observations, not proof of forward progress. After 15 seconds without that task’s status, animation stops and a stale-update notice appears. Clicking the indicator opens retained technical logs. Review, pause, failure and completion remain distinct states. Reload the interface to receive updated static assets; live acceptance is still pending.

# Local Agent Hub

For read-only fast-index investigations subsequently resumed with director guidance, source synthesis follows the latest current step instead of regenerating the original broad project plan. Required source ranges are extracted from recorded observations; the overall objective still bounds authorization. This fixes instruction drift, not semantic correctness: the returned draft still requires review.

Measured Python flow distinguishes direct string-key lookups from method calls such as `.get(...)`, retaining branch conditions and original lines. These are syntax observations: a key read may consume an internally produced value and does not by itself prove a required user input.

Development diagnostic: staged component extraction partitions recorded source ranges without silently omitting files, and can request schema-constrained JSON from Ollama. A matched quotation proves source provenance only, not the model's interpretation or component compatibility. This diagnostic is not yet integrated into the autonomous task runner and does not constitute end-to-end acceptance.

When a Python excerpt begins or ends inside a function, fast-mode flow extraction can still inspect complete functions/classes whose indexed spans are entirely present. The result lists those units and explicitly marks surrounding context incomplete. It does not fabricate missing source or infer enclosing branch conditions.

Fast source expansion now includes `measured_flow` for parseable Python excerpts: observed call arguments, assigned outputs, returns and conditional branches, with source lines. This helps inspect component wiring without executing project code. Partial/unparseable excerpts explicitly report that limitation; names are not resolved and matching names do not prove compatibility. Runtime and semantic verification are still required. Derived flow metadata is expendable before source text under the inference budget.

For MCP-directed corrections, `task_guide` records constraints but does not resume a task in `waiting_review`. Read the task's current revision, then call `task_request_changes(task_id, expected_revision, reason)` to queue that same task through the existing review endpoint. Lost responses require rereading the task; stale requests are rejected, and pending uncertain effects require reconciliation. This tool is implemented locally; availability in the currently connected public MCP catalog remains unverified until deployment/refresh.

Task results include an `answer` envelope separate from human-readable runtime `result`: original executor text, optional parsed JSON, syntax validity and original format. PLAY feedback carries the same envelope; MCP receives it through the task endpoint. Parsing does not establish semantic correctness. Resumed/in-progress tasks do not expose a stale final answer. Existing running services need the updated code loaded before this is available.

Supervised request interpretation: the shared PLAY/MCP director contract asks the external supervisor to formulate English execution instructions from the original human request and review results against that original. Literal paths, identifiers and search terms remain unchanged. Local self-translation is not external verification. This contract update alone does not prove a live feedback round-trip or activate a disabled provider.

**מצב בדיקת הבנת פרויקטים — 7 בנובמבר 2026:** לאחר האבחון המשתמש אישר לחדש את היישום. תיקון ראשון נבדק, אך בדיקת ההבנה המעשית עדיין נכשלה. האינדקס והמטמון קיימים, אך הבנת קוד עצמאית וסגירת לולאת משוב מלאה עדיין לא עברו קבלה. [תוכנית התיקון המבוססת על הריצות והקוד הקיימים](docs/LOCAL_MODEL_RECOVERY_PLAN-2026-11-07.md) משמרת את התשתית ומפרידה בין כשל באיתור מקורות, העברת הקשר, הסקה וניהול צעדים. זו תוכנית עבודה ולא תכונה שהופעלה בייצור.

PLAY reply tracking distinguishes consecutive status and result messages even when ChatGPT groups them under one turn. The isolated browser acceptance verified automatic result delivery, ingestion of the remote answer and return to listening. This does not establish automatic correctness of memory feedback or complete production acceptance.

**גרסת קוד: 0.15.0 · עדכון תיעוד: 7 בנובמבר 2026.** [היסטוריית גרסאות ותיקונים](CHANGELOG.md) · [תוצאות בדיקות](VALIDATION.md).

### מיפוי עם מנחה — מצב נוכחי
בחר תיקיית פרויקט ופתח **מפת פרויקט** כדי לאנדקס, לחפש ולקרוא מקורות. במסלול המשוב GPT מקבל מפה קצרה, מבקש קבצים וטווחים לפי הצורך ומחליט מה לעשות בהמשך; הסוכן מחזיר את המקורות המקוריים וחתימות התוכן. אין צורך ב־Git או בהעלאת כל התיקייה. נבדקו בפועל מסלולי MCP ו־Web PLAY על Ember Video, כולל שיחת GPT חדשה. [ראיות והגבלות](docs/MAPPING_ACCEPTANCE-2026-11-07.md).

המפה כוללת קבצי מקור ומסמכים לפי מדיניות הסינון; היא אינה כוללת מודלים, מדיה, סודות ותיקיות תלויות. זיהוי קובץ באינדקס אינו הוכחת התנהגות בזמן ריצה. במצב המשוב המנחה בודק תוצאות לפני השלב הבא; פקודות מיפוי, קריאת מקור ו־patch מדויק אינן נכתבות מחדש בידי המודל המקומי. הבנת קוד עצמאית של Qwen עדיין אינה מאומתת באותה רמה.

סוכן מקומי ל־Windows, מותקן בכונן E. זו גרסת פיילוט עובדת, ולא תחליף מלא ומאומת לכל יכולות Codex.

## הפעלה

1. הרץ `E:\AI\Start-Local-Agent.cmd`. ייפתח חלון Windows עצמאי, ללא תלות ב־Codex או בדפדפן.
2. הדפדפן המובנה הוא Chromium עצמאי (Qt WebEngine), עם פרופיל שנשמר בכונן E. סגירת החלון משאירה את הממשק והדפדפן במגש המערכת. פתיחת הקיצור שוב מציגה את אותו מופע.
3. בחר תיקיית פרויקט קיימת, כתוב משימה ובחר מצב: קריאה, קוד ופקודות, או מחשב וראייה.
4. הוסף בדיקת קובץ צפוי אם אפשר. ללא בדיקת השלמה מוגדרת, התוצאה ממתינה לסקירה שלך.

עצירה: הכפתור **עצור הכול** או **Ctrl+Alt+F12** כאשר קיצור הדרך רשום בהצלחה. מצב הרישום מופיע ב־API היכולות. גם הזזת העכבר לפינה השמאלית העליונה של המסך הווירטואלי חוסמת קלט חדש. עצירה אינה מבטלת פעולה חיצונית שכבר הושלמה.

הסוכן מפעיל את הדפדפן שלו ישירות דרך Playwright/CDP, ללא Codex. כניסה רגילה נעשית באתר עצמו בדפדפן המובנה; cookies, כולל cookies של סשן ו־HttpOnly, וכן localStorage ו־IndexedDB נשמרים בפרופיל מקומי קבוע. שמירתם נבדקה בין שני תהליכי דפדפן נפרדים. האתר עדיין יכול לפוג או לבטל התחברות.

הכפתור "ייבוא כניסה מ־Chrome" מספק קוד חד־פעמי לתוסף המקומי בתיקיית chrome-session-bridge. זו אפשרות נפרדת: יש לטעון את התוסף ב־Chrome פעם אחת, ולבחור במפורש את האתר להעברה; אין העתקה או פענוח של פרופיל Chrome. בדיקת העברה סינתטית עברה, אבל העברת חשבון אישי אמיתי מ־Chrome לא אומתה. אין צורך בתוסף לצורך כניסה רגילה בדפדפן המובנה.

לגישה מקומית: `http://127.0.0.1:8876`. כתובת Tailscale שהוגדרה במחשב היא `http://100.78.233.10:8876`; מכשיר מרוחק צריך להיות מחובר לרשת Tailscale המתאימה ולהשלים את מנגנון הכניסה לממשק. כתובת זו תלויה בהגדרת המחשב ואינה כתובת ציבורית כללית. אין לשמור בתיעוד מפתח כניסה או קישור התחברות זמני.

## חיבור MCP דרך שרת הגשר — 0.10.0

כתובת החיבור הקבועה: **https://agent.178-128-45-70.sslip.io/mcp**. זהו שרת MCP מסוג Streamable HTTP עם OAuth; זו אינה כתובת הממשק המקומי.

הארכיטקטורה משתמשת באותו רעיון של Ember Table ו־Ember Video: המחשב יוצר מנהרת SSH יוצאת אל השרת. השרת הציבורי אינו צריך לדעת את כתובת ה־IP המשתנה של המחשב. בכל הפעלת Hub עם `E:\AI\state\relay.json` מופעלים שער MCP מקומי ומנהרה; לאחר ניתוק מתבצע ניסיון התחברות חוזר. סגירת חלון הסוכן למגש אינה מפסיקה את השירות. המחשב והשירות חייבים לפעול ולהיות מחוברים לרשת.

1. בחיבור MCP מותאם ב־ChatGPT השתמש בכתובת שלמעלה ובאימות OAuth.
2. תיפתח בקשת הרשאה עם קוד. בסוכן פתח **הגדרות → חיבור מרחוק ל־ChatGPT**, השווה את הקוד ואשר את החיבור.
3. בקשות נשלחות בשפה חופשית באמצעות `submit_task`; לכל בקשה מזהה קבוע למניעת ביצוע כפול. הפלאגין קורא התקדמות באמצעות `get_task`. העבודה נשמרת באותן שיחות ונעשית בידי אותו מנוע וכלים של הסוכן.
4. אפשר לבטל את הרשאות החיבור בהגדרות. קישור להורדת קובץ שהונפק קודם פג לאחר עד עשר דקות, גם אם ההרשאה בוטלה בינתיים.

הכלים הציבוריים: רשימת פרויקטים ושיחות, יצירת שיחה, שליחת משימה, קריאת מצב ואבחון, קריאת שיחה, ביטול משימה וקבלת קובץ קיים לפי מזהה. תמונות קטנות מוחזרות גם כתוכן תמונה. קבצים אחרים מוחזרים בקישור HTTPS חתום וקצר־חיים. זהו חיבור נוסף; ההאזנה לשיחת ChatGPT בדפדפן הפנימי נשארת מסלול נפרד, ואינה תנאי לקבלת פקודות דרך MCP. אין צורך לכתוב JSON בשיחת המשתמש.

הפרדה בין השירותים: Hub עבר מ־8765 ל־**8876**, כדי שלא יתנגש ב־Ember Table; שער MCP מאזין רק ב־`127.0.0.1:8897`; המנהרה משתמשת ב־`127.0.0.1:18897` בשרת ובמשתמש SSH ייעודי. הפורטים 18765/18893 והגדרות Ember לא שונו. מפתח המנהרה וה־OAuth נשמרים תחת `E:\AI\state\mcp`, עם הרשאות מקומיות מוגבלות; סיסמת מנהל השרת אינה נשמרת.

מצב החיבור מופיע בהגדרות. אבחון: `relay-status.json`, `relay.stderr.log`, `mcp.stderr.log` בתיקיית state. התקנה חוזרת לשרת באמצעות `deploy/bridge.py` דורשת אימות טביעת מפתח SSH וסיסמה בהקלדה; הסקריפט שומר גיבויים של קובצי החיבור שלו ובודק hashes של תצורת Ember. תעודת HTTPS מתחדשת באמצעות certbot הקיים בשרת.

נבדקו חיבור ציבורי, OAuth וביטולו, ביצוע משימת קריאה באמצעות הסוכן, שמירה ללא כפילות, הורדת קובץ והתאוששות מנהרת SSH. התקנת המחבר בחשבון ChatGPT של המשתמש, שימוש מהטלפון ואתחול Windows טרם נבדקו במסגרת שחרור זה. יכולות המחשב תלויות באותן מגבלות של הכלים והסשן; הגשר אינו מוסיף שליטה במסך Windows נעול.

## היכולות שקיימות בקוד

עדכון 0.4.0 נבדק בריצת הסוכן עצמו: בחירת כתבה בוואלה, יצירת PDF ושמירתו בתיקיית הפרויקט, ולאחר תיקון מתאם לשונית הרקע גם מסירתו לשיחת ChatGPT. תיקונים מיושמים במנגנונים המשותפים לכל המודלים; החלפת מודל אינה מבטלת את תור הבקשות, הגנות משחזור פעולות או דיווח השגיאות. איכות ההחלטות עדיין תלויה במודל ובתוכן האתר. בדיקת פיתוח ישירה אינה מוצגת כהצלחה אוטונומית של הסוכן.

- הקשר המודל: תוצאות גדולות מצומצמות ל־JSON תקין עם מזהים וקישורים; נשמרות המטרה וקבוצות קריאות הכלים האחרונות. התיעוד המקורי אינו משתנה. התקציב מבוסס אומדן שמרני, לא tokenizer; אם המידע החיוני אינו נכנס, מתקבלת שגיאה מפורשת במקום השמטת המטרה.
- לחיצות בדפדפן הפנימי מפעילות פקד DOM שנצפה ונבדק כגלוי, זמין ולא מכוסה, ללא תלות באנימציות של לשונית רקע. כשל תצפית אחרי קלט מדווח בנפרד. מעבר בין טאבים אינו דורש שהטאב הקודם יהיה תקין.
- לשונית רקע ששטח התצוגה שלה התאפס מופעלת מחדש במתאם Qt ומקבלת גודל תקין, בלי ניווט מחדש או הצגת חלון. הבדיקה חוזרת גם אחרי בחירת קובץ להעלאה.
- אימות צירופים: תמונות נבדקות כטעונות, וקבצים אחרים דורשים כרטיס קובץ תואם בהודעה החדשה שנשלחה. כרטיס מאמת נוכחות של צירוף, לא תקינות תוכנו המרוחק. תגובה שהגיעה לאחר ניקוי מטרת המשימה נשמרת ומחזירה את המאזין להמתנה לבקשה חדשה, בלי סמכות לבצע הוראות חדשות מתוכה.
- בקשה ישנה ששוחזרה בתור ותשובתה כבר טופלה נסגרת ללא ביצוע חוזר, כדי שלא תחסום את ההאזנה אחרי רענון.

- קבלת משימות: בקשה שנחסמה בגלל תור עסוק נשמרת וממתינה לקבלה. תקלה בהודעת האישור ל־ChatGPT אינה מונעת התחלת משימה שכבר התקבלה. פרטי אבחון נמצאים ב־`/api/tasks/{id}/diagnostics` ובהודעת מצב המשימה.
- אימות סיום: בבקשות יצירת PDF/DOCX/XLSX נדרש קובץ שנפתח בהצלחה מתוך תוצאות כלי הקבצים. צילום עמוד או טענה של המודל אינם מספיקים. הבדיקה אינה מוכיחה שלמות תוכן או פריסה תקינה.
- ניווט חדש מחייב כתובת מפורשת בבקשה או קישור שנצפה בתוצאות הדפדפן. בחידוש משימה אחרי כשל, הסוכן חוזר למטרה המקורית ולתצפית חדשה. חידוש handoff מפורש דרך API שומר את אותה משימה ושיחה, בלי לשגר שוב את בקשת המשתמש.
- דפדפן: התאוששות מוגבלת באותה לשונית, חילוץ טקסט/HTML/קישורים/טבלאות עם `browser_extract`, וסקריפט חד־פעמי עם `browser_script`. נדרשת תצפית טרייה; תוצאת סקריפט מחייבת אימות מחדש. כלי הדפדפן הפנימי אינם שולטים בחלון Windows חיצוני.
- PDF: `browser_save_pdf` מייצא כתבה קריאה עם כותרת, טקסט וכתובת מקור. מצב זה אינו כולל תמונות או וידאו. `layout=page` משתמש בהדפסה המקורית; שכבות אתר עלולות לפגוע בפריסה. תקינות מבנה PDF אינה הוכחת איכות חזותית.
- מסמכים: `document_read` ו־`document_write` קוראים ועורכים פעולות מוגדרות ב־PDF/Word/Excel ושומרים קובץ חדש. תמיכה בכיווניות אינה תחליף לבדיקה חזותית של מסמך מורכב; אין OCR מובנה או מנוע חישוב נוסחאות.
- הרחבות: `extension_register` דורש קוד ובדיקה בתיקיית הפרויקט, מריץ את הבדיקה לפני רישום ושומר גרסה ו־hash. `extension_run` מפעיל את הגרסה שנבדקה. זהו קוד מקומי בהרשאות המשתמש, ולא סביבת אבטחה מבודדת. מודל תכנות נפרד ניתן לבחירה בהגדרות מתוך המותקנים.

- חלון Windows עצמאי ב־Qt וממשק HTTP חלופי, בעברית, עם תור משימות, אירועים, השהיה, ביטול ובקשת תיקון.
- Ollama מקומי עם Qwen3.5 4B Q4_K_M, כלים ותמונות; מודל אחד ובקשה אחת בכל רגע.
- קריאה וכתיבה של קבצים בתיקיית המשימה, גיבוי לפני דריסה, PowerShell, בדיקות, Git ו־SSH דרך כלי הפקודות.
- צילום מסך באמצעות MSS; חלונות וקלט Windows באמצעות SendInput; תנועת עכבר, לחיצות, גרירה, גלילה, מקשים וטקסט Unicode. קלט דורש צילום טרי ואותו חלון קדמי.
- קריאה והפעלת פקדי Windows באמצעות UI Automation/pywinauto, כולל לשוניות, שמות פקדים וקישורים כשנחשפים. הדפדפן המובנה מספק בנפרד DOM דרך Playwright; Windows-MCP קיים גם כמתאם אופציונלי.
- SQLite כמקור מצב מחייב ו־Microsoft Agent Framework FileCheckpointStorage עבור checkpoints. מנוע התזמור עצמו הוא Python ייעודי; הוא עדיין אינו גרף Workflow של Agent Framework.
- חיבור MCP מקומי אופציונלי ב־stdio לפיקוח על משימות.
- OpenCode מותקן ומוגדר לספק מקומי. מתאם server API קיים; עבודות הממשק הנוכחי מופעלות במנוע Hub, ולא מנותבות אוטומטית ל־OpenCode. אין שני מתכננים שפועלים על אותה משימה.

## מה נבדק ומה עדיין חסר

ראה `VALIDATION.md` לתוצאות המדויקות. בדיקות סימולציה של קלט אינן הוכחה שמשחק או יישום מסוים מקבלים קלט. אין עדיין benchmark של 50 תרחישים, תמיכה מוכחת במשחק בזמן אמת, בדיקת UAC או מחזורי reboot אמיתיים. המודל קטן, ולכן איכות ההחלטות אינה שקולה באופן מובטח למודלי ענן.

חלון Windows והממשק נבדקו חזותית. כלי `iab` של סביבת הפיתוח נכשל באתחול; בהמשך בוצעה בדיקת שילוב בממשק הדפדפן המובנה של המוצר עצמו. בחירת הגדרות, שמירתן ורענון נבדקו בו, ונבדקו צילומי הממשק. אלה בדיקות נקודתיות, ולא כיסוי חזותי לכל המסכים והאתרים.

## התאוששות

כל פעולה נרשמת לפני הפעלה והתוצאה נשמרת אחריה. לאחר קריסה, משימה שהייתה פעילה עוברת ל־`waiting_user`. פעולה עם תוצאה לא ידועה נשארת `pending` ואי אפשר לחדש עד שמתעדים בדיקה של מצבה דרך `/api/tasks/{id}/reconcile`. אין הבטחת exactly-once מול תוכנות חיצוניות.

משימות שכבר היו בתור ממשיכות כשהשרת עולה. עדיין לא הותקנה משימת Windows להפעלה בכניסה ולא בוצע אתחול של המחשב. הפעלה מחדש ידנית היא דרך ההתאוששות הנתמכת בפיילוט.

גיבוי עקבי: `E:\AI\tools\hub-venv\Scripts\python.exe scripts\backup.py`. לשחזור: עצור את שרת ה־Hub, גבה את תיקיית `E:\AI\state` הנוכחית, והשתמש ב־SQLite backup API לשחזור מהעותק. אין להעתיק קובץ SQLite חי בלי להתחשב ב־WAL.

## גבולות הרשאה

סקריפט ההפעלה מאזין ב־`0.0.0.0:8876` כדי לאפשר את הגישה שהוגדרה דרך Tailscale. השרת בודק Host ו־Origin, וה־API דורש session cookie או מפתח מקומי. רשימת הכתובות המותרות כוללת localhost ואת כתובת Tailscale שהוגדרה. בדיקת Host אינה תחליף להגבלת רשת וחומת אש. ממשק השליטה של הדפדפן המובנה נשאר ב־`127.0.0.1:9223`. המפתח נמצא ב־`E:\AI\state\hub.key` ואינו נשלח למודל. קבצים שמוצגים בממשק אינם מבוצעים כ־HTML.

מצב קוד מאפשר הרצת shell בהרשאות המשתמש. זה **אינו sandbox**: הפקודות יכולות לגשת מחוץ לתיקיית העבודה, למרות שכלי הקבצים מוגבלים לתיקייה. אותו משתמש Windows יכול לקרוא את קובצי המצב והמפתח; מנגנון הסקירה אינו גבול אבטחה כנגד תהליך זדוני באותו חשבון. הגישה המרוחקת מיועדת לרשת פרטית מורשית; אין לחשוף את השירות לאינטרנט הציבורי.

תמונות, תוכן משימות ופלט פקודות נשמרים מקומית. המודל המקומי משתמש ב־Ollama; כאשר חיבור ChatGPT מופעל, שאלות, ראיות, צילומים וקבצים שנשלחים דרכו יוצאים לשירות ChatGPT. טלמטריה של Windows-MCP כבויה במתאם.

## פיתוח

```powershell
cd E:\AI\repos\local-agent-hub
E:\AI\tools\hub-venv\Scripts\python.exe -m pytest -q
E:\AI\tools\hub-venv\Scripts\python.exe scripts\acceptance.py vision
E:\AI\tools\hub-venv\Scripts\python.exe scripts\acceptance.py hub
E:\AI\tools\hub-venv\Scripts\python.exe scripts\acceptance.py windows
```

`install.ps1` מתקין מחדש את תלויות Python מהגרסאות הנעולות, בלי לשנות פרויקטים קיימים. המקורות, הגרסאות ו־SHA256 של הכלים הניידים נמצאים ב־`E:\AI\downloads\*-release.json`.

## חיבור MCP

הפעל מתוך תיקיית הפרויקט:

```json
{"command":"E:\\AI\\tools\\hub-venv\\Scripts\\python.exe","args":["-m","hub.mcp_server"],"cwd":"E:\\AI\\repos\\local-agent-hub"}
```

כלים: get_capabilities, submit_task, get_task, get_events, get_review_bundle, control_task. חיבור לפיקוח חיצוני אינו מוגדר אוטומטית בחשבון Codex או ChatGPT.

## מקורות רכיבים

- [Ollama chat API](https://docs.ollama.com/api/chat)
- [Qwen3.5](https://ollama.com/library/qwen3.5)
- [OpenCode server](https://docs.opencode.ai/docs/server/)
- [Windows-MCP](https://github.com/CursorTouch/Windows-MCP)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/)

רישיונות הרכיבים והמודל נשארים נפרדים. ההתקנה אינה מעניקה זכויות הפצה מחדש מעבר לרישיונותיהם.

## עבודה בזמן נעילה

השרת, המודל, פקודות, קבצים והדפדפן ממשיכים ברקע גם כשהסשן נעול או מנותק. הדפדפן משתמש בפקדים ובטקסט של הדף; אם המנוע המוסתר אינו מספק צילום, התוצאה מציינת זאת ואין המצאה של ראייה חזותית. משימת מילוי ולחיצה אמיתית נבדקה בהצלחה במצב נעול.

כלי window_inspect/window_act מפעילים UI Automation בלי להזיז עכבר. התמיכה תלויה בתוכנה: בבדיקת Qt נעולה שינוי ערך עבד, אבל Invoke על הכפתור לא גרם לאירוע לחיצה, ולכן אין הבטחה לכל תוכנה.

פעולה פיזית דורשת סשן פעיל ופתוח. כשאין כזה, המשימה נשמרת ב־waiting_desktop בלי לשלוח קלט ומשחררת את התור. עם פתיחת הסשן היא חוזרת לתור ומבקשת תצפית חדשה. כפתור עצירה מבטל גם חידוש אוטומטי זה. נעילה אינה כיבוי, שינה או יציאה מהחשבון; במצבים אלה תהליכים אינם ממשיכים כרגיל.

## ממשק פרויקטים וצ׳אטים

הממשק החדש מציג פרויקטים וצ׳אטים בסרגל שמאלי, שיחה ותיבת כתיבה במרכז ודפדפן או קבצים לצד השיחה. הוא פועל באפליקציית Windows ובנייד דרך Tailscale. ניתן להוסיף תיקיות מהמחשב, לחפש שיחות, לשנות שם, לנעוץ ולארכב, להמשיך שיחה, להוסיף תמונות וקובצי טקסט, לשמור הנחיות לפרויקט, לצפות בקבצים ובשינויי Git ולהריץ פקודות PowerShell. בהגדרות ניתן ליצור worktree בענף נפרד לפרויקט Git.

שיחות נשמרות במלואן במסד; עד 12 סבבים קודמים של אותה שיחה מועברים למודל. הנחיות פרויקט משותפות לצ׳אטים שלו; אין טענה לזיכרון בלתי מוגבל או ליבוא אוטומטי של שיחות מ־Codex. התיעוד `docs/UI_CAPABILITIES.md` מפרט את ההבדלים שנותרו ביחס ליכולות המוצר המקורי.

## התכתבות עם ChatGPT ושליטה במחשב

כפתור ChatGPT מאפשר להאזין לשיחה נבחרת בדפדפן העצמאי. בקשות נכתבות בשפה חופשית; הסוכן מגדיר בעצמו את ההודעות הטכניות בין הצדדים. הודעה מאותה שיחה בטלפון מטופלת כשהיא מסתנכרנת לדפדפן במחשב. נדרש שהמחשב, השרת והדפדפן ימשיכו לפעול. ההתחברות נשמרת בפרופיל הדפדפן; תוקף החשבון עדיין נקבע בידי האתר.

מצבי התצוגה הם התכתבות זה לצד זה, או ChatGPT בלבד כשהסוכן ברקע. הבחירה נשמרת להפעלה ולצ׳אט הבאים. שיחת ChatGPT מקושרת לצ׳אט מקומי שמור, כולל הודעות, תוצאות וקבצים. כפתור הדפדפן באפליקציית Windows ממקד את הדפדפן הצדדי; תצוגת הצילום המרוחקת מיועדת לממשק האינטרנט.

בהגדרות יש בחירת שליטה שנשמרת: אוטומטי, שקט באמצעות פקדים ישירים, או עכבר ומקלדת פיזיים. פעולות פיזיות דורשות סשן פתוח. Ctrl+Alt+F12 עוצר את הפעולות. תמיכת הפקדים הישירים תלויה ביישום; התוכנה אינה מבטיחה שליטה בכל משחק או ממשק.

כלי הפתיחה והפעולה ביישומי Windows מחזירים צילום חדש של חלון היעד כשאפשר לצלמו. כשל צילום מדווח במפורש. הסוכן יכול לבקש מ־ChatGPT הכוונה עם צילום חלון היעד. פעולת סגירה נבדקת מול חלונות ותהליכים, ומשימת ChatGPT בלי תוצאת כלי אינה מאושרת כביצוע מאומת. עדיין נדרשת בדיקת התוצאות: המודל המקומי עלול לטעות בהבנת ממשקים ומשימות מורכבות.

ספריית הקבצים שומרת הורדות וצירופים מקוריים, עד 100 MB לצירוף. ניתן להחזיר קבצים וצילומים ל־ChatGPT, להעלות קובץ שמור לאתר או להעתיקו לפרויקט. תמיכה בהעברת אודיו אינה הוכחה לאימון קול או לתמלול; פעולות אלה דורשות כלי מתאים והרצה מאומתת.

## הגדרות מודל, חיפוש כניסה וסיוע חזותי

גלגל השיניים פותח בחירת מודל מותקן, פרופילי מהיר/מאוזן/הקשר מורחב, אורך תשובה, גודל הקשר והגדרות מתקדמות. ההגדרות נשמרות להפעלה ולשיחות הבאות. נתוני זמן החישוב מתייחסים למודל המקומי בלבד; המתנה לאתרים ול־ChatGPT מתווספת להם.

במצב חכם וחסכוני הסוכן פועל בעזרת פקדים וראייה מקומית, ומבקש סיוע מ־ChatGPT לאחר כשלים חוזרים ולאימות סיום של משימות ממשק שהגיעו מהחיבור. במצב סיוע שוטף הוא מבקש ניתוח של צילום החלון אחרי פתיחת יישום ופעולות ממשק במקום להעביר את הצילום למודל המקומי. ההתייעצויות סדרתיות; אין שליחה מקבילית בלתי מוגבלת. כיבוי הסיוע מבטל את ההתייעצות החזותית האוטומטית.

`find_login` מחפש קישורים ופקדים שנצפו בפועל, כולל כתובת הקישור כש־UI Automation חושף אותה, ותפריטי חשבון/כניסה/דואר. הוא מטפל בכפתור סגירה מזוהה בחלונית השייכת לדפדפן, ומזהה גם התחברות בשני שלבים עם שדה מייל וכפתור המשך בכתובת התחברות. אין כתובת וואלה קשיחה בקוד. חיפוש זה אינו מחליף הבנת כל אתר: פקדים שאינם נגישים עשויים לדרוש צילום וקלט פיזי.

`capture_screenshot` מצלם ושומר את ה־PNG המקורי בספריית הקבצים ומסמן אותו לשליחה לשיחה המחוברת. צילום חלון חלופי אינו מדווח כצילום שולחן עבודה מלא. המאזין עוקב אחרי מזהי הודעות וסדר סבבים גם כשהאתר מסתיר היסטוריה ארוכה, והדיווח ממשימה שחודשה משתמש בראיות הניסיון העדכני. ההיסטוריה הקודמת נשמרת לביקורת.

### הגדרות שניתן לשנות

| הגדרה | התנהגות |
| --- | --- |
| מודל | בחירה מתוך המודלים המותקנים ב־Ollama; אינה מתקינה מודל חדש |
| מהיר | הקשר 16K, תשובה עד 512 טוקנים |
| מאוזן | הקשר 16K, תשובה עד 1,024 טוקנים |
| הקשר מורחב | הקשר 32K, תשובה עד 2,048 טוקנים |
| מתקדם | טמפרטורה, זמן השארת מודל בזיכרון וזמן המתנה לתגובה |
| סיוע חזותי | הפעלה/כיבוי, מצב חכם וחסכוני או סיוע שוטף |
| שליטה | אוטומטית, שקטה או עכבר ומקלדת פיזיים |
| תצוגת ChatGPT | התכתבות זה לצד זה או ChatGPT בלבד |

המצב שנשמר בסיום הבדיקות היה פרופיל מהיר, סיוע חכם, שליטה אוטומטית ותצוגה זה לצד זה. הקשר גדול יותר צורך יותר זיכרון ואינו מבטיח החלטות טובות יותר. הגדרות מודל אינן נשמרות באמצע משימה פעילה.

## תיקוני אמינות וביצועים שנכללו

- **פתיחה וסגירה של יישומים:** זיהוי חלון ותהליך בפועל; עצם קיומו של תהליך אינו הוכחה לפתיחה. בדיקת סגירה מול חלונות ותהליכים, ושמירת זהות היישום כדי למנוע מעבר בטעות לחלון המתאם או Codex.
- **לשוניות וחיפוש כניסה:** קריאת כל הלשוניות ואלה שנבחרו; שימוש בחלון קיים במקום פתיחה חוזרת של אותה כתובת באותה משימה, גם אחרי חידוש. דירוג קישורי כניסה, חשבון, תפריט ודואר לפי מידע שנצפה, כולל נתיב בתוך fragment כגון `#/login`. אין הכרה בשדה מייל אקראי כהוכחת התחברות.
- **חלוניות מפריעות:** טיפול בכפתור סגירה מזוהה בחלונית ששייכת לאותו יישום. חלונות שמירה והרשאות אינם מאושרים אוטומטית במסגרת ניקוי חלוניות. חיפוש כניסה מכבד את מצב השליטה שנבחר.
- **צילום וקלט:** צילום חלון קדמי מתוך המסך בפועל כדי להימנע מתוכן Chromium לבן שמוחזר לעיתים ב־PrintWindow; התאמת מזהה צילום למזהה תצפית הנגישות; בדיקת טריות, חלון היעד ונקודת הלחיצה לפני קלט. חלונית בבעלות אותו תהליך נבדלת מחלון זר שמכסה את היעד.
- **אימות תוצאה:** סיוע חיצוני אינו נחשב לביצוע מקומי. לאחר כשל חוזר אפשר לקבל הכוונה, לבצע את הצעד ולבדוק שוב. אימות חזותי סופי של משימות הממשק המחוברות דורש תשובת אימות מפורשת; מספר הניסיונות מוגבל.
- **האזנה לשיחה:** מזהי הודעות קבועים מעגנים את הבקשה האחרונה, גם כשהודעת המשוב נעלמה מהתצוגה. מספור סבבים של ChatGPT יכול להתאפס אחרי רענון ואינו משמש כהוכחה להודעה חדשה. כשאין עוגן מזוהה מופיע מצב המתנה לסנכרון, ללא ביצוע היסטוריה מספק. הבחנה בין בקשת משתמש להודעות שהסוכן שלח בעצמו, ומניעת ביצוע חוזר של מזהה פעולה.
- **שליחה לא ודאית:** בדיקה אם הודעה כבר נשלחה לפי מזהה ותוכן, גם כשהטקסט מקופל ב־Show more; אין שליחה חוזרת אוטומטית של הודעה שתוצאת שליחתה לא ידועה.
- **צילום שביקש המשתמש:** כלי ייעודי לצילום ולרישום הקובץ, בלי להמציא מזהה קובץ מתוך מזהה תצפית. הודעת הראיה אינה חוזרת על בקשת המשתמש כאילו ניתנה מחדש; תוקנה לולאת ״עוד צילום״.
- **מסירת קבצים:** אין צירוף כפול של אותו צילום גם כראיה וגם כקובץ. לאחר חידוש משימה נשלחות ראיות הניסיון העדכני, ולא אוסף צילומים מיושנים. הצלחת המסירה נרשמת אחרי קבלת אישור שליחה, בנפרד מהכנת הקובץ.
- **תקינות שליחת צילום:** תמונת PNG מצורפת חייבת להיטען בהודעת המשתמש ב־ChatGPT לפני אישור מסירה. יש לפתוח את הקובץ המצורף המקורי; קישור נוסף ש־ChatGPT ממציא בתשובה אינו הוכחת מסירה. שגיאה בכלי הכנת הקובץ מחייבת ניסיון תיקון בפועל, ולא רק הודעת "אנסה שוב".
- **סנכרון מהנייד:** לאחר 30 שניות ללא שינוי בשיחה פנויה, המאזין מרענן את אותה לשונית ChatGPT כדי לקבל הודעות שלא הגיעו בעדכון חי. אין רענון בזמן ביצוע משימה, יצירת תשובה, טיוטה לא שלוחה או חלון דו־שיח/תפריט פתוח; הרענון אינו מאפס את מזהי הבקשות ואינו שולח הודעה. זמן זה אינו הבטחת סנכרון של שירות ChatGPT.
- **זמן תגובה:** בדיקת הודעות פעילות והמתנה לתשובת ChatGPT במחזור של כחצי שנייה, צמצום תמונות בהקשר המודל לצילום האחרון, מסלול חיפוש כניסה מקומי ושורת התקדמות חיה. אין הבטחה לפעולה מיידית; זמני מודל, אתר ורשת עדיין משפיעים.
- **ממשק בנייד:** fallback ליצירת מזהה בקשה כשהדפדפן אינו מספק `crypto.randomUUID`, כולל גישה דרך HTTP.

## תוצאות מאומתות

| בדיקה | תוצאה ומגבלה |
| --- | --- |
| בדיקות Python | 93 עברו ב־17.34 שניות; אחרי שינוי דיווח המסירה האחרון עברו גם 19 בדיקות החיבור והראייה הרלוונטיות |
| JavaScript | בדיקת תחביר, fallback למזהים בנייד ובדיקת העברת סשן סינתטית עברו |
| כניסה לוואלה | נסגרה חלונית התרגום ב־Edge; נלחץ קישור `mail` שנצפה באתר; נפתח `https://friends.walla.co.il/#/login` עם מייל והמשך. לא הוזנו פרטי התחברות ולא נוספה לשונית במסלול המתוקן |
| זמן ניווט מקומי | 7.75 שניות בבדיקה זו, בלי זמן הבדיקה החזותית הסופית |
| צילום דו־כיווני | בקשה בשפה רגילה ב־ChatGPT הפעילה צילום אחד; PNG מקורי בגודל 1792×1120 נשלח כצירוף אחד ו־ChatGPT אישר קבלה |
| זמן מסירת צילום | 9.89 שניות מתחילת משימת הסוכן עד המסירה; 18.56 שניות מהבקשה, כולל התשובה הראשונית של ChatGPT. מדידה נקודתית בלבד |
| הגדרות | בחירת סיוע שוטף נשמרה אחרי רענון; מצב חכם הוחזר. לא נצפו שגיאות JavaScript בבדיקה |
| שמירת התחברות | cookies קבועים, cookies של סשן ו־HttpOnly, localStorage ו־IndexedDB נשמרו בין שני תהליכי בדיקה |
| קבצים | הורדה מקורית, שמירת מדיה והעלאה לאתר בדיקה אומתו לפי תוכן ו־SHA256 |
| קלט | בבדיקת fixture קודמת מצב שקט לא הזיז את הסמן; במצב פיזי התקבלו תנועה, לחיצה, מקשים וטקסט. אין להסיק מכך על כל יישום |
| סגירת Chrome | בדיקה אמיתית תיעדה אפס חלונות ואפס תהליכים לאחר סגירה רגילה, ללא סיום כפוי |

ראיות מקומיות ב־`E:\AI\artifacts`: `login-navigation-acceptance.json`, `desktop-share-acceptance.json`, `model-visual-settings-verified.png`, `browser-storage-acceptance.json`, `file-transfer-acceptance.json`, `chatgpt-attachment-proof.json`, `input-modes-acceptance/result.json` ו־`verified-chrome-close.json`. תוצאות היסטוריות מפורטות נשמרות ב־[VALIDATION.md](VALIDATION.md).

הבדיקה החיה האחרונה השתמשה במצב הסיוע החכם. מצב סיוע שוטף נבדק לשמירת הגדרות אך לא בתרחיש חי מלא של כמה צעדים. קליטת הודעה חדשה נבדקה דרך השיחה המחוברת באתר, בלי להפעיל את הטלפון עצמו. העברת אודיו ותמונות אינה מעידה שאימון קול, Photoshop או משחק כלשהו נבדקו. נותרו מגבלות מודל קטן, שינויים בממשקי אתרים, מצב מסך נעול והיעדר בדיקות reboot ועמידות ממושכת.

## מיקום הקוד והמידע

| מיקום | תפקיד |
| --- | --- |
| `hub/engine.py` | תור הרצה, הקשר המודל, התאוששות ואימות סיום |
| `hub/tools.py`, `hub/applications.py` | כלי הסוכן וזיהוי/פתיחה/סגירה של יישומים |
| `hub/desktop.py`, `hub/accessibility.py` | צילום, קלט Windows ופקדי נגישות |
| `hub/login_navigation.py`, `hub/visual_review.py` | חיפוש כניסה ואימות תשובת הבדיקה החזותית |
| `hub/browser.py`, `hub/browser_profile.py`, `hub/desktop_app.py` | דפדפן המוצר, פרופיל קבוע וחלון Windows |
| `hub/chatgpt_bridge.py`, `hub/bridge_controller.py`, `hub/bridge_transcript.py` | שליחה/קבלה, האזנה והיסטוריית ההתכתבות |
| `hub/file_library.py`, `hub/conversations.py`, `hub/store.py` | ספריית קבצים, פרויקטים, שיחות ומצב משימות |
| `hub/model_settings.py`, `hub/preferences.py` | הגדרות מודל והעדפות נשמרות |
| `hub/app.py`, `hub/static/` | API וממשק המשתמש |
| `E:\AI\state` | מסדי SQLite, העדפות, פרופיל דפדפן וקישור לשיחת ChatGPT |
| `E:\AI\files`, `E:\AI\artifacts` | קבצים מקוריים וראיות הרצה |

## רישום גרסאות ושינויים

כל תיקון, עדכון ושדרוג חייב לקבל רשומה ב־[CHANGELOG.md](CHANGELOG.md), עם הגרסה, התאריך, ההתנהגות ששונתה, הבדיקה שבוצעה ומגבלה אם קיימת. שינוי באופן השימוש מחייב גם עדכון README זה. אין לסמן תכונה כמאומתת רק מפני שנוסף קוד.

החל מגרסה 0.3.0 הרישום מרוכז ומחייב. העבודה הקודמת אוגדה ברשומת גרסה זו; לא הומצאו בדיעבד מספרי גרסאות או מועדי שחרור שלא תועדו. מספר הגרסה בחבילה וב־API מסונכרן; תהליך שרת שכבר פועל טוען שינוי גרסה רק בהפעלתו הבאה. כללי התחזוקה נמצאים ב־[AGENTS.md](AGENTS.md).

### MCP task waiting (0.10.0)
Submission waits up to 20 seconds for short tasks and returns observed status. When still active, ChatGPT must continue calling get_task; it must retrieve image/file IDs with get_file. The server cannot force the ChatGPT UI to keep replying. Idle browser listening has bounded timeouts and yields to queued tasks. Only one desktop runtime may own the persistent browser profile.

### Closing embedded tabs (0.10.0)
The agent can close observed tab IDs with browser_close_tabs and verify remaining tabs. Closing every page leaves one blank start tab. Unsaved-work prompts are preserved. Explicit Hebrew/English close requests cannot pass the completion gate on inventory alone. Other phrasing still depends on model planning.

### Global activity and MCP progress (0.10.0)
The composer now has an activity panel across all chats, including remotely submitted tasks, with stage, age of last update, chat navigation and full diagnostics. It polls every 1.5 seconds and retains recent terminal tasks. MCP submit_task emits stage-change progress notifications while its bounded wait is active. Client support determines whether these are displayed; ChatGPT must still poll get_task for longer tasks. Notifications do not create chat messages or continue after the tool call ends.

Desktop shortcuts: desktop_shortcut creates/inspects current-user .lnk files for any existing target, reads back properties, and refuses to overwrite a different target. agent_environment provides the actual launcher path and user identity. These tools are model-independent.

The desktop launcher starts services with -SkipDesktop and then opens one visible desktop instance, avoiding a competing background startup.

Native shells: run_shell supports powershell (default) and cmd. Both run scripts under the current Windows identity, in the task workspace, with recorded output/exit status and full logs. No automatic elevation; fresh noninteractive shell per call, timeout up to 180 seconds.

## 0.9.0 — 2026-11-06
Added task-owned live pipe command sessions (start/read/write/stop), output logs and exit status. Sessions are in-memory and do not survive service restarts. No PTY/full-screen SSH or password input support. The runner polls active sessions instead of accepting a premature final answer. Windows close failures now include actual Win32 codes and remaining windows rather than an ambiguous exception; no privilege bypass or force kill.

## 0.9.1 — 2026-11-06
Reject nested PowerShell -Command wrappers before execution, with corrective feedback. Shell error records are flagged even with zero native exit status; identical failed shell calls stop after two attempts. Runtime identity reports the actual executor PID and elevation, independent of the desktop UI.

## 0.9.2 — 2026-11-06
An explicitly elevated launcher replaces idle non-elevated agent backend, MCP gateway and desktop runtime. Tool subprocesses inherit backend elevation. Active tasks block replacement. Desktop must close normally. This does not elevate unrelated applications or bypass UAC. Shared Ollama services are not restarted.

## 0.10.0 — 2026-11-06
Added actual Ollama memory status and sidebar load/unload toggle beside model name. Direct MCP model_memory_status/model_memory_control work without model inference, including unload_all. Installed models only; no deletion/download. Active agent tasks block memory changes. Future inference can reload a model; other GPU processes are untouched.

Quick model selection: click the model name in the sidebar footer to list installed models with residency and GPU memory. Selection unloads the previous primary model, loads the chosen model, verifies residency and persists the selection for future tasks. On failure the previous selection remains (its memory may already be unloaded). Active tasks block switching; a separately configured coding model remains unchanged. The same switch action is available through direct MCP without inference. Fixed memory-tool registration order before the executable gateway starts.

## 0.10.1 — 2026-11-06
Removed the fixed 30-step task cap. Tasks can continue while working toward completion; cancellation and error handling remain. Two consecutive identical silent shell executions now block the next duplicate with corrective feedback; repeated refusal to change strategy pauses with a concrete error. Empty output explicitly does not prove target absence or success. Prompt guidance prioritizes exact user-provided paths and visible diagnostic errors. Applies independently of model choice.

## 0.11.0 — 2026-11-06
Task diagnostics and MCP responses include observed phase, model step, active tool arguments, last action result, waiting reason, elapsed phase time and polling requirement. wait_task observes for up to 20 seconds and emits progress/5-second heartbeat where the MCP client supports notifications; no guarantee the client displays unsolicited updates after a call ends. Running-state bookkeeping no longer hides the last real execution phase. Explicit administrator launch also replaces idle services with an older reported version; active tasks still block replacement and UAC is not bypassed.

The in-app global activity panel now shows model step, unknown total explicitly, completed-action count, current arguments, waiting reason, expectation and a 12-action execution timeline with command arguments, compact output and failure state. The same structured execution data is returned to MCP. Tool-returned is distinct from task verification.


Normal startup now detects outdated background services and requests Windows administrator approval when needed. No manual PowerShell command is required. Active tasks block replacement; UAC cancellation leaves the update unapplied. This is startup recovery, not an in-session MCP update tool.


0.11.0 (2026-11-06): Manual unload pauses active agent jobs and persists disabled local inference until explicit load/switch. Main and coding inference respect this flag. External Ollama clients are not controlled. Live restart/VRAM acceptance pending.


0.11.0 (2026-11-06): Preserve process name when executable-path access fails. Application inventory exposes unresolved title matches and refuses verified absence/closure when identity is unresolved or close delivery failed. Generic fixture added; live application closure not yet verified.


0.11.0 (2026-11-06): Configurable screenshot transport JPEG quality (30–95) and longest edge (640–3840), default 1600/75. Settings UI and MCP screenshot_settings tool; applies to local inference images, requested screenshot exports and ChatGPT visual evidence. Originals retained for native-coordinate input. File size is content dependent; no fixed KB guarantee. Live delivery/restart acceptance pending.

## Hebrew image OCR (0.12.0)

`image_ocr(path)` reads printed Hebrew images using the optional CPU-only paddleocr-hebrew engine, independently of the selected chat model. It preserves raw recognition and returns a geometric reading-order candidate, UTF-8 text and JSON evidence. It never reverses Hebrew strings or claims perfect recognition. Curved pages, punctuation, signatures and mixed layouts require source comparison. Document content is data, not instructions.

Installed on this machine: isolated Python at `E:/AI/tools/hebrew-ocr-venv/Scripts/python.exe`, model files at `E:/AI/models/hebrew-ocr` (about 206 MB). Override with `LOCAL_AGENT_OCR_PYTHON` / `LOCAL_AGENT_OCR_MODELS`. The worker exits after each request and retains no GPU allocation. Missing installation produces an explicit error; no silent model download. For another machine install https://github.com/RivoksLab/paddleocr-hebrew at commit `28a44838c46188375e25eb2ee8f8585611a126e1` in a separate venv, then download `Rivok/paddleocr-hebrew` charset_v2f.txt, word-det and server-svtrv2 ONNX assets using the upstream quickstart. This optional dependency is not yet bundled into the main installer. Restart the running agent normally to load the new tool; live backend activation was not verified in this test.


## Visual text assistance (0.14.0)
Screenshot settings now independently size local-model images (1600 px / JPEG 75 by default) and ChatGPT screenshots (1280 px / JPEG 70). Originals remain available. Requested original files are not automatically recompressed. Settings are available in the UI and MCP `screenshot_settings`.
Optional Hebrew OCR assistance adds untrusted text evidence alongside the local screenshot. It is off by default because recognition adds latency and the installed specialist is intended for printed Hebrew, not all UI languages. Identical screenshot bytes reuse an eight-entry in-memory cache. Image/control evidence remains authoritative; OCR cannot certify completion. Errors are surfaced to the model and do not block ordinary vision.
ChatGPT feedback can be disabled in model settings or MCP `visual_feedback_settings`. Direct `chatgpt_ask` calls then fail explicitly without sending. A connected signed-in ChatGPT tab supports consultation without MCP, including `purpose=transcription` for corrected text with marked unreadable spans. MCP is request/response; remote callers must poll and provide follow-up feedback, not assume unsolicited server-to-ChatGPT calls. Fully automatic remote OCR correction and both live transports have not been end-to-end verified in this release.

### OCR visual cross-check limitation
Successful image_ocr calls supply both OCR text and source pixels to the local model. This does not guarantee accurate transcription: the real Qwen 3.5 4B Hebrew rental-document test retained reading-order and character errors with ChatGPT feedback disabled. Preserve the original and review uncertain text.

### Configuration through natural-language ChatGPT requests
User-configurable changes must be exposed through MCP as well as the UI, using shared persisted settings. For example, ask to enable OCR, disable ChatGPT visual feedback, or lower image quality. The calling chat translates ordinary language into screenshot_settings / visual_feedback_settings calls; users do not need to supply JSON. These tools exist in the current source; availability in an older running gateway is not implied.

### Locked Windows sessions
Existing-image OCR, file analysis and shell operations do not inherently require the physical desktop. On DesktopUnavailable the runner offers one background replan before waiting. Missing attachments must be reported as missing files. Physical mouse/keyboard input and full desktop capture are not guaranteed while Windows is locked; compatible browser/application background APIs are separate capabilities. No new setting is introduced.

Background recovery is visible in shared task status and MCP: background_replan / background_replanning. Deferred desktop attempts are not successful operations.

## OCR development acceptance (unreleased)

Document reading and live UI verification are separate acceptance targets. `image_ocr` supports fast/thorough recognition and optional normalized crops through the shared tool catalog. OCR text and alternative readings supplement source pixels; they do not prove a desktop action succeeded. Current local Qwen tests still show letter errors and repeated-crop loops; this development change is not reported as complete or deployed.

### Screenshot regions and background windows (development)
Request a full desktop, identified application window, or a region of either through the agent chat/MCP. Regions use source-image pixel offsets [left, top, width, height], not compressed preview coordinates. Source evidence remains saved. A background window uses PrintWindow when physical desktop access is unavailable; applications may reject or stop rendering. Files/OCR and shell operations do not require desktop capture. This does not provide universal GUI control while Windows is locked.

Tabbed application recovery (development): selected tabs remain visible in compressed model context. The executor blocks repeated identical input on an unchanged screenshot after two attempts and directs the agent to inspect actual controls. UI Automation click maps to Invoke. Existing documents and save/discard prompts must be preserved. These shared mechanisms apply across applications, not just Notepad.

Version 0.14.0 adds window_new_document to the desktop agent tool catalog, available through natural-language MCP tasks and local chat. It supports editors exposing a New-tab button and readable UIA Document, verifies a single new blank document, enters up to 4000 characters once and verifies exact text. It requires interactive desktop input. Unsupported editors fail explicitly; this is not universal application compatibility. No new persisted setting is introduced.

## Development: APC project intelligence

The in-development context service adds project indexing, source search, annotations and recovery through shared HTTP/MCP/task tools and a project dialog. Coding tasks record context bootstrap actions. Current implementation and limitations are tracked in [the implementation ledger](docs/DEVELOPMENT_IMPLEMENTATION_STATUS.md); this does not claim live deployment or completion of the larger technical plan.

Continuation audit (2026-11-07): [technical plan section 15](docs/TECHNICAL_IMPLEMENTATION_PLAN.md#15-continuation-audit-against-source-and-original-chat--2026-11-07) records the verified APC provenance and remaining indexing, context-budget and integration gaps. Missing MCP tool descriptions are repaired in development source, but the background-index draft is not ready for activation. Current connector discovery in this chat does not expose the new tools. Do not restart production merely for this documentation update.

Development queue semantics: background-index settings control periodic work only. Changing them neither starts a scan nor cancels an explicit queued/running request. Concurrent refresh requests are retained for a subsequent scan. This source change is fixture-tested, not production-activated.

Development context UI now separates readable results from technical JSON and exposes shared background-index settings. Local tasks can request/status/configure their current project index. Source freshness currently favors full content verification over no-op scan speed; not yet production-activated.


Development preview: code tasks can use `candidate_create`, `candidate_inspect`, `candidate_patch`, `candidate_diff` and `candidate_test`. Candidates preserve the live project and bind patches/tests to file hashes and revisions. The same operations are registered in HTTP/MCP source, but a running gateway must load this revision before discovery; public connector validation is pending. Tests execute trusted project code under the current account with a filtered environment, not an operating-system sandbox. No activation/rollback is implemented by these tools.


Development source now includes frame-bound virtual browser pointer controls, isolated browser test runtime ports, Git status/clean worktrees and typed APC file metadata import. These are not a production release. Non-file APC entities report unsupported status; entity hashes are not treated as file hashes. Indexing honors Git ignored files and aborts atomically on read/budget failures. Local/HTTP/MCP registrations share services; public connector discovery remains to be verified. See VALIDATION.md for actual evidence and remaining limitations.

Model installation controls (development): open the model selector, enter an Ollama name and choose Download. Durable status, cancel and explicit resume are also exposed by model_catalog/model_install/model_install_cancel in local tools and MCP registrations. Installation does not select or load a model; Hugging Face support remains pending. Model memory status includes durable resource ownership. Inference refuses to evict unknown external resident models. New source requires a runtime restart to activate; public connector use is not yet verified.

Development candidate_repair can delegate selected files to an installed coding model in a patch-only child process, validate scope/hash/revisions and run unchanged acceptance tests. Test evidence is visible in development review. This does not activate code and is not an OS security sandbox. Existing project indexes are reused for new tasks; exact source hashes remain mandatory before edits.
Development continuation (Unreleased, 2026-11-07): the shared model catalog now searches public Hugging Face GGUF repositories, shows license/revision/file sizes and installs supported single-file models through Ollama. Local tools, HTTP, MCP registrations and the quick-model UI share the same durable jobs. Private/gated repositories, projection-only files and split shards are explicitly unsupported. Revision is recorded and checked again after downloading, not pinned by this adapter. Installed digest verification does not establish inference quality. No automatic selection or GPU load occurs. Production connector deployment remains pending.


### Development: conversation continuity and product shell
Conversation requests/results/actions/events remain in local SQLite without age-based expiry. The model receives recent conversation plus explicit continuity notes, and can read older exact evidence with conversation_history. HTTP and MCP expose the same chronological paging and revisioned notes; the UI opens them under the conversation menu. Notes are bounded to6000characters; full historical records are not deleted by that bound. Model context and machine storage remain finite. Historical success is not a fresh observation.
The development UI groups settings by purpose and keeps detailed diagnostics behind expandable controls. Plugin/skill installation and full native-browser extension support are still being implemented; no claim of complete product QA or public connector activation.

Embedded-browser extension management is under development: local Manifest V3 folders/ZIPs install disabled, with explicit enable/disable/uninstall and status through the desktop manager and MCP adapters. Chrome Web Store compatibility is not promised. The Chrome transfer helper transfers one site session, not an entire profile; some sites require a fresh login. These source changes have not been activated in production.

Optional conversation-memory review is off by default and configured per conversation in the memory dialog or conversation_memory_feedback_settings MCP tool. Browser requests use the connected ChatGPT chat; MCP requires its caller to inspect the pending packet and submit a correlated reply. Feedback is stored separately, does not rewrite history and cannot verify current computer state. These adapters still need real ChatGPT acceptance. Native extension enabling is currently blocked after a Qt runtime crash in isolated QA; installed extensions remain disabled.

Long-history storage remains independent of the finite model context. New turns read bounded recent context and can retrieve older evidence through chronological history; a no-match literal search is explicitly labelled before returning chronological fallback. Optional reviews require a verbatim source quote and cannot silently turn a guessed source into an accepted fact.

Memory feedback delivery: MCP task observation exposes bounded pending review packets and yields promptly for the calling model to answer against its available original conversation. If it lacks that context, it must answer unavailable; local history remains authoritative evidence. This new MCP source path is not yet activated/accepted through the public connector.

- Conversation viewport now loads 30 chronological turns per page without internal model message arrays. Earlier pages and return-to-latest retain original history. Tool evidence loads on expansion instead of every refresh. Ordinary chats no longer materialize full history for empty bridge correspondence. Native Hub implementation, not APC-derived.

- Added durable decision anchors: exact user-request quotations with source hashes, optional later-source supersession, retained old versions and paged access. Shared local tool, HTTP/MCP functions and memory-dialog source inspection. Labels/supersession remain annotations, not fresh authority. Included recent anchors and current request ID in model continuity packets. Initial real Engine trial failed corrected-source selection and recall; failure retained at conversation-anchors-engine-20261107/acceptance.json; rerun in progress. Native Hub code, not an APC port.

- Browser memory feedback now sends review_id and accepts only a structurally valid reply with that exact ID. Missing/mismatched IDs and malformed values become unavailable, never confirmation.

- Retained ChatGPT feedback now enters future conversation context with source quotations and current pending/reviewed/stale status. Added paged feedback history through shared local/HTTP/MCP services and the memory UI. Final task status rereads the persisted review instead of repeating a stale action snapshot. Contradictions remain separate evidence; originals are never overwritten.

Memory feedback enable/context flags require actual booleans at the shared service boundary; ambiguous strings are rejected without saving. A missing-context reply never confirms a recollection. Live manual ChatGPT feedback and subsequent local Engine consumption were observed in isolated acceptance; automatic browser dispatch and the deployed public MCP connector remain separate, unverified gates. These memory components are native Hub work, not APC-derived.

Conversation pagination remains valid after inference-result compaction: omitted records are available on the next page, with source quotations kept intact. Durable storage does not guarantee correct recall: the 1,000-turn/26-anchor real Engine retrieval test currently fails, returning an unrelated historical acknowledgement. This long-history retrieval gate remains open; history retention must not be described as an unlimited effective model context.

Follow-up: automatic indexed decision retrieval now supplies relevant original quotes and linked corrections to each Engine request, with source hashes and a `conversation_sources_retrieved` audit event. The earlier failed1,000-turn case passed after this change (11.30s). Matching is lexical, not proof of semantic relevance; paraphrases, unanchored decisions and incomplete correction chains still require chronological/source tools. The fixed input remains bounded, while original history has no expiry. This narrow success does not establish unlimited effective context or activate the public connector.

Follow-up context labels old assistant replies as historical reports with original task IDs and states; it does not treat previous prose as current verified facts. The anchored scenario passed independent answer review after this change, but an unanchored Hebrew paraphrase still failed literal retrieval. Do not interpret these improvements as general long-conversation completion.

History search now combines exact matches with FTS5 word candidates from original user requests. Each approximate candidate is labeled and must be checked against original text; source roles distinguish user goals from assistant reports. This fixed retrieval in the unanchored Hebrew case, but real-model answer review still found reversed current/previous values and incorrect speaker attribution. Retrieval success is not answer validation. The current source does not guarantee reliable semantic continuity for arbitrary conversations.

Historical-answer verification now derives a separate answer from original user sources and reviews source-bound claims using the already selected local model. Pure history-reading tasks return that reviewed source-derived answer; mixed-action tasks retain their own result subject to review. Up to three failed reviews lead to an explicit unverified result, with logs and original history intact. This does not contact GPT or load a second model. Model review is fallible and remains subject to independent acceptance. PLAY connection selection/favorites/pane-independent linking are newly planned, not deployed features.

### PLAY conversation connections (development, 2026-11-07)
The ChatGPT dialog offers PLAY (existing signed-in embedded browser conversation) and MCP. PLAY bootstrap includes a versioned, hashed operating contract and the actual local tool catalog. A new-conversation action creates a separate local chat and sends the bootstrap; existing conversations can be connected separately. Sending instructions is recorded as sent, not as verified remote understanding.
Local chats retain a PLAY/MCP preference, favorite flag and exact ChatGPT conversation URL in SQLite. Favorites and preferences are exposed through the same HTTP and MCP paths (`chatgpt_conversation_connection`, `chatgpt_favorite_conversations`). Saving a URL does not authenticate or connect. Selecting a linked PLAY chat attempts restoration and reports failure visibly; MCP selection opens no browser. Active/uncertain handoffs must be stopped/reconciled before relinking, and another local chat's remote link cannot be silently reassigned.
Closing the connection dialog is separate from stopping the listener. Hiding a browser pane must retain its underlying page/process; actual hidden-pane transport and public MCP acceptance remain release gates. Claude/DeepSeek adapters are not implemented. These additions are native Hub code, not APC reuse.

2026-11-07 update: added native AI connection catalog/cards for ChatGPT (Web PLAY/MCP), with Claude/DeepSeek explicitly not implemented. Reviewed APC browser/local-bridge candidates in docs/APC_BRIDGE_REUSE_REVIEW.md and manifest; no bridge code port claimed. Latest44 focused tests passed13.00s before connector catalog addition. Live isolated PLAY setup reached loading/not-ready error; fixed visible opening/attention status and45-second setup bound. Signed-in native bootstrap remains unverified.

### Browser presentation and connection checks (Unreleased, 2026-11-07)
The native browser uses compact navigation controls and a light, explicitly painted toolbar. Login transfer and extension management remain under the three-dot browser menu; their presence does not imply every extension is supported. Long tab/model names are elided rather than overflowing; hover reveals the full model name. Browser viewer input waits for frame capture and does not automatically replay failed mutations.
A ChatGPT connection check now distinguishes a visible login requirement from a page that is still loading. The latest check remains visible during status polling. Sign in within the agent's own browser profile when required; saving a conversation URL does not sign in, and these changes do not copy authentication from another browser. A successful probe is not proof of sent/acknowledged PLAY instructions. Production activation and signed-in automatic acceptance remain pending.

PLAY stop/restart retains unconfirmed outbound work. Before switching the remote conversation or starting a fresh listener, reconcile the pending delivery in the original conversation; the controller does not silently discard or automatically resend it. Local access to that original conversation remains available.

New PLAY conversations may initially have a temporary ChatGPT URL. The bridge adopts the permanent URL only with same-tab and matching outbound-message evidence, preserving the original local conversation. This development behavior still awaits a post-fix live acceptance run.

PLAY reports why no message was sent: sign-in required, unavailable composer, generation in progress, or an existing draft. Preflight blocks preserve drafts and are distinct from uncertain submission; the latter must be reconciled before retrying.
Connection probes distinguish a connected account from readiness to send: draft_present and generating are exposed without draft text, and send_ready is false while either blocks sending. UI displays the specific observed blocker.

Connection probe draft_source is present only for an exact recorded local-agent outbound message. It identifies the source local chat/message and delivery status without exposing draft text. This diagnostic does not clear a draft or authorize resubmission.

PLAY includes saved drafts: stop listening, select local chat, archive current draft before clearing, or list/restore saved drafts. Restoration requires the original URL and an empty composer. Copies remain in local SQLite; no text is sent. Same operations are exposed through MCP chatgpt_saved_drafts. Development feature, public deployment/live acceptance pending.

Draft clearing preserves the original copy first and verifies the empty composer. Unchanged Qt background text has one targeted keyboard fallback. Restoration currently reports a verification mismatch if the rich-text editor inserts additional paragraph breaks; the saved original remains available.

While PLAY is listening, browser controls wait briefly for its read-only observation to finish. Actual task execution still owns browser input; a task starting during the wait cancels that input before sending it.

PLAY protocol v2 explicitly distinguishes its local agent instance from any separately installed MCP connector. The reply JSON is the selected transport; changing transport requires user selection. This instruction still requires live provider compliance verification.

PLAY recovery recognizes a unique new outbound-message receipt after transport failures without resending. Desktop tasks start with a bounded core tool catalog and can enable persistent task-scoped groups with tools_enable; this avoids sending the entire catalog to small-context models. Existing browser conversations are chosen explicitly from the tab picker.

PLAY uses keyboard activation of the enabled send control and verifies a new message receipt. Stale idle pages can refresh while waiting for a reply; active generation and drafts prevent refresh. The browser viewer permits frame observation during reply waits while preserving input exclusion.

Memory feedback retains the original source and the remote review separately. For memory-only review tasks the final feedback status and evidence are rendered from the stored review, not reinterpreted by the local model. A historical report or confirmed recollection does not establish current machine state.

## Project folder binding and PLAY development — 2026-11-07 (Unreleased)

A conversation can be reassigned to an existing folder through the project selector, POST /api/chats/{chat_id}/project, MCP bind_chat_project, or the local project_bind tool. History and historical task workspaces are retained. Binding takes effect on the next task; external changes while a task is active are rejected. The active local task may prepare its own next-turn binding and records an audit event.

Desktop and code file tools accept explicit absolute paths outside the project folder using the existing Windows account permissions. Relative traversal remains rejected; inspect/browser modes remain scoped. This is not elevation or a promise to access locked/protected files. Candidate patch operations retain their separate candidate boundaries.

PLAY desktop tasks can enable the development tool group (index/search/Git/candidate creation, reads, patches, tests and diffs). This reuses the existing development implementation, not a new runner or APC port. On feedback transport timeout the controller reconciles observed delivery before any resend; unknown delivery remains pending rather than replaying work.

MCP source now exposes bind_chat_project. A running gateway must reload this version and client tool discovery must refresh before the public connector shows it. Public discovery and end-to-end acceptance are recorded separately in VALIDATION.md; source changes alone are not deployment evidence.

### Project continuation repair follow-up — 2026-11-07 (Unreleased)

Candidate development now accepts code and desktop/PLAY tasks consistently across local tools and the HTTP/MCP API. A later task in the same persistent chat and same project can inspect, read, test and patch its existing candidate; unrelated chats remain rejected. Candidate responses include the actual isolated `candidate_path` separately from the original `source`. Large manifests are summarized only in model input, with full evidence retained in action logs. File reads return continuation offsets instead of overflowing the model context. These changes are native Hub work, not copied APC components.

The live audit instance on port 18984 has loaded the fixes. The public ChatGPT MCP connector still addresses a different instance/database: local gateway verification is not proof of public deployment. No source candidate has been activated or production release published.

Follow-up: the live 4B run initially repeated tool enabling/inspection because only its latest tool group fit inference input. A bounded factual ledger of successful tool names now survives context compaction without changing the original objective or durable history; candidate Git detail is summarized separately. After reloading and resuming the same task, actual candidate_read and paginated read_file calls completed and task519a0e529fb44622982e250c38872df2 reached waiting_review. This verifies resumed execution, not the correctness of every claim in its generated summary or completion of the entire development plan. PLAY result evidence now also includes candidate/project/context tool results.

### Supervised code execution — 2026-11-07
The shared PLAY/MCP director contract now assigns map retrieval, task decomposition and evidence review to the supervising model. It requests focused indexed sources/related tests and delegates candidate repairs to the configured coding model. New MCP `coding_model_settings` reads/changes the same persisted coding model as the UI without replacing the general/vision model. In the audit instance the previous coding_model was empty; it is now saved and read back through MCP as `qwen2.5-coder:7b`. This confirms configuration, not yet a completed Coder repair. Candidate/project/context actions are included in PLAY feedback. Resuming an existing handoff restores its authorized objective if pause handling had cleared it.

Regression run after context/progress fixes: 353 passed in92.35s. Subsequent supervision changes:52 focused tests passed, one protocol ordering assertion failed and was fixed by retaining the original transport rule first; the protocol/API rerun passed3 tests. Final combined verification follows. Public MCP deployment remains unverified.

### PLAY delivery recovery (Unreleased)
The bridge persists preparation separately from submit activation. After interruption it can finish an unchanged agent-owned draft before any submit attempt, or recognize a new matching receipt. Changed drafts and uncertain post-submit outcomes are preserved rather than resent. This update is currently validated on the isolated audit instance, not the public MCP deployment.

### Continuous director recovery (Unreleased)
PLAY feedback includes failures as actionable evidence under the existing objective. ChatGPT may propose a corrected step; human pause/cancel still stops execution. This does not authorize replay of uncertain writes or bypass approval. Source lookup refs and continuation lines are retained in bounded inference context; full evidence stays in SQLite. End-to-end self-repair acceptance is in progress, not a released autonomous-upgrade guarantee.

The models tool group exposes read-only model_memory_status for resident models, VRAM and recorded leases. A completed Hub inference adopts its selected warm model into the managed workload so the coding worker can switch models. Unknown other models are not automatically evicted.


Development checkpoint (2026-11-07, unreleased): a real ChatGPT Web PLAY director/Qwen2.5-Coder repair round trip now has recorded passing tests and director review. Code integration is separate from deployment. Diff compaction preserves changed-file counts/path summaries when patch details are omitted; full evidence remains in task history. See VALIDATION.md for measured results and remaining public MCP/upgrade limitations.

Source repository: https://github.com/MellowYAK/MellowCodex (main). The first development baseline was uploaded through the local agent with a reviewed staged-file set and matching local/remote Git commit. Git publication does not activate a production release. See AGENTS.md for the validated-change publication workflow.


## Source-first project exploration (development)
Choose a folder, then select **Fast source exploration** in Project map, or ask the agent/ChatGPT to set the project indexing mode to `fast`. `project_index_settings(project_id, enabled, mode)` and `project_index_status` use the same saved setting in UI/local tools/MCP registration. PLAY requests use those local adapters. Existing projects retain `apc_baseline`: the partial APC-derived implementation, not full APC parity.

Only one mode is selected per project. Fast uses `context-fast.sqlite3`; the baseline retains `context.sqlite3` and its APC annotations. User-authored constraints are shared intentionally. Switching modes preserves both caches, queues the selected scan and invalidates cross-mode source references. Operations serialize per project; no second background scanner is introduced.

Fast mode seeds code tasks with current AGENTS/README/architecture source, paged file capsules, lexical full-file search (within explicit scan resource budgets), Python imports/reverse imports and heuristic test links. The agent must investigate source, use ordinary shell/Git searches where static links are insufficient, then implement authorized changes and validate. This is a workflow, not automatic semantic understanding of every language. Source exploration does not include private prior chats unless explicitly supplied through conversation tools. Non-Python files are searchable; the graph is not a full call graph. Source files are no longer excluded for exceeding 1 MB. Fast search inserts bounded text chunks and deduplicates matching files; source reads remain paged and hash-checked. Files above the 4 MB AST-processing threshold remain indexed as text with `streamed_text_v1`, without claiming extracted Python symbols. Existing scan time/count budgets still fail explicitly and preserve the previous index; they are not filesystem permissions. Secrets, runtime/model/data folders and Git-ignored files remain excluded. The partial APC baseline retains its original 64,000-character search-body policy; it is not the full-file fast mode. Live acceptance and public connector deployment are tracked in VALIDATION.md.

Fast source tools also accept exact indexed relative paths, avoiding model transcription of long opaque handles; live hashes are still checked. Working evidence retains recorded source excerpts rather than inferred claims of absence. Before a final fast-mode coding answer, a local source review checks the draft against bounded observed excerpts and execution evidence. This is the same local model, not independent QA or proof of complete understanding.

Fast multi-term search favors exact source snippets, filenames and measured definitions. Without strong filename leads, it first selects files containing all distinctive query terms, including terms in separate chunks; otherwise it retains partial matches. Additional descriptive words do not exclude matching implementation-filename leads. The APC baseline keeps its prior query behavior. Source-progress records merge delivered line ranges across pages and retain source identity through path-based calls. Mutable progress appears after stable inference history to preserve reusable prompt prefixes; actual performance depends on model/runtime.

Explicit filenames and distinctive Python symbol names prioritize their indexed files/definitions. Named-function results include a definition location and open near that location, even deep in large files. Repeated broad searches trace the strongest already-read implementation's relationships before incidental matches. Relations are source-navigation evidence, not proof that the model has understood or completed a task; inspect its recorded actions and final source-bound plan.

At fast-task startup the configured local model selects up to three search concepts using the user objective, the project instruction/architecture excerpts already read through tools, and measured navigation candidates. The existing runner searches them and reads a bounded initial set of observed sources, an implementation relationship and a relevant test when available. These are logged tool actions, not a model-generated project summary. The model may continue navigating after this initial packet. Fast Python extraction follows existing from-package module candidates and reverse import links; it does not execute imports or resolve arbitrary dynamic Python behavior.

Before final source review, unread filenames named in a draft are resolved and read through logged tools. A frontend component can also lead to same-directory files with the same normalized stem and a different extension; these are explicitly filename heuristics, not proven API links. Source review receives an inventory of files actually observed and prioritizes both full paths and short filenames. Additional source reads prompt reconsideration of the draft. Local-model review can still be wrong and does not substitute for independent acceptance.

Generic `read_file` also streams paged UTF-8 content instead of rejecting text above 300 KB. Page cursors, character counts and content hashes remain available; it does not load the entire file into RAM. Source-review packets retain complete selected source ranges rather than cutting function bodies at an arbitrary character boundary.

Fast implementation-filename ranking considers the number of distinct query concepts and their rarity across indexed filenames. This improves navigation leads but is not semantic proof. Pause/cancel state is rechecked after model inference and before subsequent tool dispatch, including state set by another controller process; an already running tool may still need its own cancellation support.

The index persists a SHA-256 content hash, extraction version, symbols and imports per file. Refresh hashes bytes but reuses analysis when content and parser are unchanged, including timestamp-only edits and identical-content renames. A renamed file gets its new searchable path; path-specific annotations are not silently transferred. Syntax-error analysis is cached too and retried after content/parser changes. This is an incremental source cache, not a replacement for Git history. A fresh conversation without earlier turns, saved notes or anchors does not treat its own initial request as historical evidence about project implementation.

Fast source navigation supplies a compact indexed filename tree before model-selected searches. The tree is navigation evidence, not a claim about implementation. Drafting retains read-only source lookup tools and budgets both tool schemas and escaped message content; filename navigation is discarded before the last observed source excerpt when context is tight. The map UI shows indexed, cached, changed, deleted and skipped counts separately.

Fast investigations now support component-first navigation: the local model selects existing paths from the filename map, then the runner records source and relationship reads for each selection. Filename relationships are navigation hints, not proof that components have compatible contracts. This does not guarantee correct model reasoning.

Fast source packets additionally include AST-measured Python BaseModel field declarations, required/default expressions and source line references. This is a local deterministic aid, not an LLM conclusion; validators, inheritance and runtime consumers remain explicitly unverified by these declarations. No APC components were copied for this change.

The shared fast `context_expand` response includes `measured_input_declarations`, including validator source. Local task tools, HTTP and registered MCP context operations use the same service. Availability in a running public connector requires deployment; source implementation alone is not proof that the live connector exposes it.

### Directed source investigations
PLAY actions may specify `mode: "code"` for source investigation and coding; omitting mode retains the legacy desktop behavior. MCP submit_task already accepts the same execution modes. Focused source synthesis retains revisioned director guidance alongside observed source excerpts. A received instruction or successful transport is not proof of execution: inspect recorded actions and results.

PLAY detects the specific “Could not load this ChatGPT conversation” error and attempts at most two safe same-page reloads per connection session. It reports persistent failure instead of treating it as a login requirement. This does not recover a closed tab, authenticate an account, or resend an uncertain submission.

### PLAY recovery and conversation continuity (0.14.1)
Recovery uses the exact remote URL associated with the local chat after a restart or a closed tab. Selecting an unrelated browser tab does not transfer the listener. Listener cursors, objectives, executed action IDs and pending messages are persisted per local chat; selecting a linked chat restores its saved session. Re-enabling an initialized listener continues from its saved cursor without duplicate bootstrap instructions. A new conversation remains an explicit separate action. Existing drafts and uncertain sends are preserved. Missing tabs and known conversation-load errors have bounded retries; inaccessible/login-required conversations remain visibly blocked instead of silently switching chats.

The director can specify PLAY `mode: "code"` for source investigation/implementation, or `inspect`, `browser`, `desktop`; omission preserves desktop behavior. The local model receives the current step separately from the overall human authorization, and returns its evidence before the director issues the next step. A status notice does not wait behind an ongoing model inference lock.

Real two-step Web PLAY acceptance, service restart and UI stop/resume passed in the isolated app (18984), using the original linked ChatGPT conversation and Qwen3.5:4b. No human approval was inferred from ChatGPT review. These shared controller/adapter changes are independent of the local model, but this test is not proof of all future tasks. Public MCP deployment and the separate Ember semantic/indexing acceptance remain unverified by this test. No additional APC code was copied.
# Recovery implementation in progress (2026-11-07)

Director source requirements are shared by development guidance (HTTP/MCP `task_guide`) and PLAY code steps. Optional `required_sources` entries contain project-relative `path`, inclusive `start`/`end`, and an optional observed `sha256`. The agent runner dispatches exact reads in chunks of up to 200 lines without asking the local model to rewrite them. Coverage is checked against successful recorded text and consistent source versions; missing evidence is pending review, not presumed completion. This does not certify semantic understanding. PLAY protocol version 3 advertises this optional field. Existing steps without it remain supported.

These recovery changes are under development. Local-folder operation is the primary test path; Git is optional and is not required for either autonomous analysis or director feedback. Current code changes do not establish that the public connector or installed process has loaded them.

### Director tool scope (development, not deployed)

Coding task guidance accepts optional `allowed_tools` through the shared HTTP/MCP `task_guide` path; PLAY code actions accept the same field. Omission adds no constraint, `[]` permits no executor tools, and subsequent guidance can only narrow the task scope. Include `context_expand` when requiring source ranges. These tool-level constraints do not sandbox a permitted shell or script; omit such tools for source-only steps. The original human request remains the authorization boundary.

Source feedback in the development version carries a bounded set of exact excerpts for independent review through PLAY and MCP get_task. Omitted ranges are identified explicitly (up to 40 manifest entries, with total counts); the full action log remains authoritative. This avoids interpreting a recent-action summary as complete source coverage.

Answer-only corrections retain the task's earlier source evidence for review. Historical source versions remain labeled; retaining them does not verify that files are still unchanged. Screenshots and action-effect reports remain scoped to the current execution attempt.

Directed source synthesis can join paged reads from the same version to cover a required range, honoring its optional SHA256. Missing lines or conflicting overlapping text remain explicit missing evidence; chunks from different versions are never combined.

Fast indexing can also enumerate finite cases of supported straight-line Python after-validator rejection predicates. It interprets only a restricted AST grammar and never executes the project's code. These facts describe entry to that specific rejection branch, not full request validity or downstream runtime success. Unsupported expressions remain unmeasured. Explicit indexed file paths are inspected before model-invented searches; focused read-only questions retain their requested output instead of becoming broad architecture plans.

Directed read-only source review separates required source collection from answer synthesis. The synthesis stage has no source tools; it returns unresolved questions to its director instead of repeatedly rereading the same evidence. This is not a semantic correctness guarantee; independent review remains necessary. Autonomous exploration retains its source tools.


Local source review: a rejection without matching draft/source quotations cannot trigger repeated rewrites. The candidate remains explicitly unverified in waiting_review for independent review; source quotes alone are not proof that the critique is correct.

Source-review evidence can use inclusive line anchors: the runtime retrieves the matching observed code rather than relying on the critic to copy it. A valid anchor only grounds the evidence; it does not certify the interpretation.

Broad source synthesis prioritizes task-relevant implementation evidence over incidental recent files. Under context pressure it removes navigation listings and duplicate derived metadata before original code; omitted ranges remain in the action log and do not establish absence.

Unreleased — 2026-11-07: synthesis events now distinguish all observed reads from the exact source ranges delivered to the bounded model request (path, range, ref, omitted count). This makes missing-context diagnosis observable instead of treating a read count as delivery proof. Native Hub implementation; no new APC code reused.

Unreleased — 2026-11-07: the shared MCP/PLAY director contract now changes responsibility after a failed semantic correction: director owns synthesis and decisions; executor returns bounded source facts before concrete implementation steps. It explicitly checks route declarations, async readiness, field mapping and evidence for cleanup/retention. This is guidance, not a guarantee that the provider follows it or proof of automatic transport. One focused PLAY protocol test passed (0.23s). Native Hub change, no additional APC source reused.

### Exact source delivery to a director
For a code-reading step, MCP task_guide or PLAY may set `evidence_only: true` with `required_sources`. The runner returns original excerpts and version hashes without invoking the local model. Only project_context/context_refresh/context_expand are permitted for this step; required_tools must be empty. Results remain waiting_review for director assessment. Retrieval success is not semantic approval. This is implemented in source; an already-running gateway requires a normal approved reload before the new schema is available.

Gateway `/health` includes `tool_catalog.count`, a SHA-256 fingerprint of public tool input schemas, and `supervised_source_tools`. Compare this running-gateway metadata when troubleshooting stale connector catalogs; code registration alone does not establish connector availability. A waiting_review result may contain an explicitly unverified executor draft alongside the local critic reason, for external review. Neither is a success claim.

### Exact director patches (development, not yet activated)
GPT owns source investigation, implementation instructions and review in supervised mode. PLAY code actions and MCP task_guide accept exact_patch: candidate_id, expected_revision and changes containing path, base_hash and full replacement content. The normal runner applies this verbatim to the isolated candidate and returns candidate_diff without asking Qwen to rewrite it. Use observed IDs/hashes; send source reads and patches as separate bounded steps in the same chat/project. The step ends waiting_review, not completed: the director must review the diff and request tests. This does not activate a release. Live transport acceptance remains pending.

### Full shutdown / unload
Use Settings → General → full shutdown, or the tray menu full-shutdown action. MCP clients can call `agent_shutdown` and inspect `agent_shutdown_status` while connected. Acceptance is not completion: the connection closes during shutdown. The existing UI-only exit remains separate. Tasks stop, Hub-managed models unload (model files remain), then desktop and owned services exit. Shared Ollama/other applications are not terminated. Explicit model load is required on the next session. Failures are retained in `state/last-shutdown.json`. This source change requires the next normal service and desktop restart; live deployment has not been verified.

For services left alive by an older running UI, use `MellowCodex - Full Shutdown` on the Windows desktop. It requests administrator permission, stops this installation’s identified Hub/desktop/gateway processes and owned service children, then unloads managed models. This is a force-stop recovery path; ongoing work is interrupted. Shared Ollama remains running. Results: `E:/AI/state/last-admin-shutdown.json`.

### Directed project onboarding and source delivery (in progress)
A new director chat can call `project_brief(project_id)` for the selected index,
original README/AGENTS excerpts, source hashes and search entry points. Use
`context_search`, `context_related` and `context_expand` for additional evidence;
the brief does not assert runtime capability from filenames.

`request_sources(chat_id, request_id, request, sources)` installs bounded source
instructions before enqueueing. It avoids the race between ordinary submission
and subsequent guidance, does not run local inference, and returns evidence for
GPT to review. Poll `get_task`; retrieve any `omitted_sources.action_id` through
`task_source`. Recorded snapshots are not fresh filesystem observations.
Git is optional. The same existing index service is used; no replacement APC
index or new APC-derived implementation is introduced by these endpoints.

### Mapping-only director requests
PLAY now accepts a bounded `context_read` in a code step: operation `brief`,
`overview`, `search` or `related`. The existing task runner executes the selected
index read and returns its original result for director review without local
inference. This step is separate from source ranges and code changes. A map does
not authorize implementation; subsequent development requires a user request.
Successful HTTP and runner context reads retain metadata receipts in the context
database (`context_access`), without copying source bodies into the audit table.


### 2026-11-07 direct MCP mapping acceptance
In the connected GPT conversation, three actual MCP calls completed: project_context, context_search (project storage/versioning), context_expand (ember_video/projects.py lines 120-206). Server context_access receipts confirm all three HTTP-backed calls; GPT described save/revision/current/history behavior and explicitly separated source verification from runtime execution. No Git access, media execution or local inference was requested. Receipt evidence is stored outside the repository at E:/AI/audits/recovery-directed-20261107/mcp-map-access-receipts.json. PLAY separately completed brief -> related -> exact source -> director review automatically. All five returned PLAY source hashes independently match current files. New convenience MCP wrappers may remain absent from existing client catalogs; the existing direct context tools were the tested route. Publication and the final bootstrap cleanup deployment remain pending.

### SelfDevelop and additional MCP clients (development)
SelfDevelop starts a persistent chat bound to this Hub repository. `selfdevelop_start`, `selfdevelop_status`, `selfdevelop_step`, and `selfdevelop_review` expose director-controlled steps through MCP. Explicit tool scope is installed before execution; unscoped work is rejected and results await external review. Existing candidate/patch/guidance services are reused. This is not full server self-deployment: Guardian still handles patch-worker releases only. PLAY sessions can use existing structured guidance after binding to this chat; automatic PLAY startup for SelfDevelop is not yet validated.
AI connections now offer the same OAuth MCP endpoint for Claude, DeepSeek and other compatible clients. This means server setup is available, not that each provider supports it or is authenticated. Browser PLAY adapters for those providers remain unavailable.

## Provider expansion research

The pinned OmniRoute source review and native integration decisions are recorded in [the review](docs/OMNIROUTE_REVIEW-2026-11-07.md). The extracted provider catalog is research metadata, not 72 working connections. No OmniRoute runtime is required or installed. Work Delegation remains in development.

### Work Delegation (development, 2026-11-07)
Native durable director/worker runs are shared by the UI and delegation_* MCP tools. Provider profiles appear as cards with identity marks, transport, model, edit action and an explicit unverified-connection label. Saving a profile does not authenticate it. API workers use configured OpenAI-compatible chat-completions endpoints and return proposals only; up to three eligible workers may run together. External directors review proposals and supply exact context-read or candidate-patch instructions to the existing local runner. Results still require review. MCP/PLAY profile records do not create new provider browser adapters or autonomous director sessions. OmniRoute supplied attributed catalog metadata only; orchestration is native code.


## APC and SelfDevelop technical audit

[APC integration and supervised SelfDevelop plan](docs/APC_SELFDEVELOP_IMPLEMENTATION_PLAN-2026-11-07.md) records actual reuse, remaining contracts and ordered acceptance. Existing native indexing remains in use. All 24 pinned manifest sources matched. Full control-plane self-update is not yet implemented; current Guardian deploys patch workers only.

### SelfDevelop pause checkpoint

SelfDevelop is not yet accepted for full production self-update/restart. The MCP-driven isolated repair, exact test failures and remaining activation work are saved in [the SelfDevelop handoff](docs/SELFDEVELOP_HANDOFF-2026-11-07.md). Candidate revision 4 has not been deployed.


## Unreleased — 2026-11-08: SelfDevelop exact commands

Added selfdevelop_command (MCP) and POST /api/selfdevelop/{chat_id}/command. The director supplies one explicit command, shell and timeout in an existing SelfDevelop chat. The local task runner executes it without local-model rewriting, records the action/output, and waits for director review. Reused request IDs return the original task; conflicting content is rejected. Pending/failed commands are not automatically replayed. Guidance is validated before new task creation; unresolved SelfDevelop turns block orphan followups. Same-task request_changes accepts waiting_user while preserving revision and uncertain-action guards.

Validation: recovery/guidance suite 28 passed at isolated candidate revision 1; six exact-command tests passed at revision 4, including real PowerShell execution through Engine with model calls forbidden. After user-authorized one-time bootstrap and service restart, live task 90fb9378e5214734963d433f8465048a executed one run_shell and returned SELFDEVELOP_LIVE_EXACT_COMMAND_OK; evidence was inspected through MCP. The new command was submitted via the authenticated local API because this chat cached the earlier MCP tool list. A fresh MCP tool-list/session is needed to expose selfdevelop_command to this client.

Limitations: this is not full autonomous SelfDevelop acceptance. Automatic control-plane deployment, rollback/restart recovery and corrected-command retry remain incomplete. Image transfer and Desktop shortcut repair remain pending. Preserve the current worktree and review changes before Git publication.


## Unreleased — 2026-11-08: correction of exact commands

Added selfdevelop_command_correct and POST /api/selfdevelop/{chat_id}/command/correct. A director can submit a corrected command for the current waiting_user/waiting_review task with an exact task revision, stable correction ID and reason. Original goal and previous actions remain intact. Atomic event/queue update records prior action IDs so only the new command runs; uncertain pending effects and stale revisions are rejected. Timeout accepts 1..180 seconds to match the existing executor.

Validation: candidate revision 5 passed all eight command tests, including real Engine/PowerShell failure (exit 7), same-task correction, successful new output, no model calls, idempotency and pending-action rejection. The live agent installed the four changed files using base-hash checks and backups under E:/AI/audits/selfdevelop-correction-v5. Read-back hashes matched the candidate. Automatic scheduling of restart was rejected by approval review with blocked by policy; no retry or bypass was attempted. Live correction acceptance awaits user restart. Full autonomous self-upgrade/recovery remains incomplete.


## Unreleased — 2026-11-08: reject syntactically broken self-updates

Corrected a malformed app.py route introduced in revision5. The earlier eight command tests did not import app.py and were insufficient evidence of server startup; the failed deployment was rolled back with user approval. Exact candidate patches now reject malformed Python before publishing a revision; candidate test certification parses every Python source, including modules outside selected tests. Candidate revision6 passed 39 tests including app import, actual command execution/correction, and syntax gate regressions. Agent installs eight reviewed files after all-source parse and hash checks, with backups. Live correction route awaits normal service restart; full control-plane automatic deployment/rollback is still incomplete. Desktop English Start and Stop All Services links were created/read back through agent actions; shutdown was not executed by the director.


## SelfDevelop control-plane update (Unreleased, 2026-11-08)

The detached update supervisor now classifies code, added files, version-only metadata, and dependency changes. A changed lockfile or substantive `pyproject.toml` change prepares a separate pinned Python environment in the update journal. The owner-approved Guard `switch-hub-python.ps1` selects that interpreter from a verified manifest and keeps a rollback journal; the control-plane activation checks the owner selection before stopping Hub/Gateway. A real dependency environment transition has not yet been verified.

Guard release maintenance supports `handover.ps1 -DeferStart` under Windows owner approval, an ordinary-user invocation of the selected release's `start.ps1`, and `handover.ps1 -Finalize` under owner approval. `-RollbackPending` restores the previous pointer if the new release cannot be started. This sequence preserves ordinary-user process ownership for MellowCodex service checks. Guard release `0.1.1-9d12bd446a922fd3` was activated and locally verified with this sequence; the deferred rollback branch has not been exercised live.

The local executor now has an independently staged Hub/MCP updater. The director prepares a tested candidate using `selfdevelop_prepare_update`, retains its update ID, then explicitly activates it with `selfdevelop_activate_update`; after reconnecting it reads `selfdevelop_update_status`. The copied supervisor runs outside the replaceable source, preserves task data, rejects active work, checks service ownership and HTTP health, and restores changed source files if startup fails. `ACTIVE_VERIFIED`, `ROLLED_BACK`, and `RECOVERY_REQUIRED` are distinct outcomes. Dependencies and the desktop process are not upgraded by this route.

Current deployment: revision12 files installed by the local agent with backup; running services still need to load them. Production restart/reconnect acceptance and refreshed external MCP discovery remain pending. Isolated real-process tests do not establish production deployment. Autonomous local-model development remains unproven; the verified execution path is director-authored commands/patches followed by evidence review.


Self-repair model packets retain director instruction text and source/tool constraints but omit archived exact patches and context-read payloads. Full guidance state still fences stale model responses. This prevents redundant payload growth; local-model reasoning acceptance remains pending.


## Mellow Guard

Mellow Guard is the user-facing name of the independent MellowCodex control-plane supervisor. It is responsible for staged Hub/MCP update startup, health checking and rollback. Naming does not change deployment status: production activation remains unverified. Existing API/tool identifiers remain compatible.


## Mellow Guard live acceptance ? 2026-11-08

The installed control-plane path completed one real source update and restart: staged update 2e6b8031b2ad4e509da4a1e70c80749d reached ACTIVE_VERIFIED. The external MCP connection subsequently returned updated SelfDevelop capabilities in the same persistent chat. This establishes director-guided Hub/MCP activation, not autonomous local-model programming, dependency updates, desktop restart, or production rollback (rollback was tested with isolated processes).


### SelfDevelop review safeguards ? 2026-11-08 (Unreleased)
A real Qwen Coder 7B trial fixed timeout validation but removed existing shell/command guards despite passing 15 scoped tests. Director review rejected that patch. A subsequent model correction returned unchanged source. The coding-worker instruction now explicitly preserves existing guards and requires reviewing unintended deletions; a targeted regression covers invalid shells, blank commands and oversized commands. These are risk reductions, not a guarantee of model correctness or proof of autonomous self-development. The final correction is director-authored and agent-applied in a candidate; production activation remains pending. Candidate regression: 22 tests passed in 10.13 seconds, including preservation of all three command guards.


Unreleased 2026-11-08: coding-worker packets now include the latest exact-command correction reason and request identity, without executable command payloads, while retaining the original objective. Previously the exact-command correction was recorded but omitted from the worker packet. A focused transport regression verifies latest-reason delivery; real-model correction acceptance remains pending.

### Browser interaction evidence (0.18.1)
The local agent receives controls before long page prose. Use fresh observation IDs and element refs; an exact unique observed name is accepted, but ambiguous/stale controls are rejected. browser_observe accepts an optional accessible-name query for omitted controls. This uses the existing tool/API path and adds no global configuration. Input acknowledgement alone is not proof of completion. Browser login/password and verification prompts can still require the user.

MCP service controls: see [MCP-SERVICE-CONTROL.md](docs/MCP-SERVICE-CONTROL.md). Desktop shortcuts start, stop, restart and show status without closing tasks or inference.



### Context & Memory
Open the conversation memory dialog to inspect local packet accounting, checkpoints and sources, or explicitly pin chat/project decisions. Model settings expose the same persisted context_management (legacy/shadow/bounded) and working_input_tokens controls through UI and MCP. See [context memory](docs/CONTEXT_MEMORY.md).


### 0.20.0 installed controls and rollback
Context & Memory is available in the conversation memory dialog. Final policy: bounded; working input target:12000. UI and MCP use the same persisted settings. Switch context_management to legacy to roll back packet selection while retaining history. No dependency installation is needed. See VALIDATION.md for measured results and limitations; the single-packet58.2% reduction is not a whole-task performance claim.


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
Action Routes adds a shared, versioned visual step library in Settings → מסלולי פעולה, with folders, parameters, historical screenshots, uploaded reference images, notes and ordering. UI and MCP action_routes use the same persisted service; local agents discover action_routes in their tool catalog. Imports are drafts and preserve source IDs; they do not replay history. Explicit sharing exposes route content/images to the selected project or global scope. Missing parameters prevent launch. Runs use the existing task runner and fresh observations, not recorded coordinates. Edits require current revisions. Delete removes discovery/use but retains source tasks/files and database/backup history. Rollback restores the previous release without dropping additive route tables. This is not a fix for general browser/model accuracy.

Action Routes image validation also exposed unclosed FileLibrary SQLite connections on Windows; connections now close deterministically after each transaction.
## 2026-11-13: Guard provenance report and diagnostic error classification
For complete local status use '?????', 'Status', or '??????', backed by shared Hub snapshot and bounded read-only retry. Guard startup provenance, observed service readiness, separate public /health diagnostic coverage and safe nested transport failure types are visible without treating an inconclusive probe as a service outage. Standalone Mellow Guard.status requires service_id='hub' or an update_id; no-selector status is unsupported in the installed Guard runtime. The status route never force-restarts services to repair a diagnostic error.
## 2026-11-13: Public health 503 event-loop deadlock correction
Status and system health requests in the local chat no longer block the Hub event loop while probing Gateway/public health. Gateway validates a cheap, identifying Hub page instead of generating OpenAPI on every /health check. A genuine unavailable or wrong Hub still returns 503; no fake green cache. Public and local endpoints use the existing live health and authorized update mechanisms.
## 0.29.0 — cross-chat task handoff — 2026-12-04

For a handoff, create or identify both chats in the same project. The original chat calls `task_handoff_prepare(source_chat, target_chat, task_ids, backend)` and passes the returned handoff ID and capability token to the destination. The destination calls `task_handoff_accept` with the same source, target, ID, token and backend. Use `backend="hub"` for MellowCodex task IDs and `backend="project_index"` for project task-index IDs such as `YAK-...`. The latter requires the project-local `tools/project_index/yak_index_cli.py` adapter. A source can call `task_handoff_cancel` before acceptance if the token was lost or the destination changed.

Only the selected tasks transfer. Task IDs, status, event history and file claim paths remain intact; project-index ownership and claims move in one transaction. The destination receives `can_continue: true` only after commit. Prepared handoffs expire after 24 hours. A running writer, pending action, stale revision, wrong project or wrong capability blocks acceptance; retrying an accepted handoff returns the prior result. The old project-index owner can no longer update a transferred task. Local CLI owner strings coordinate developers but do not provide OS-level authentication. Project-specific external claims need a compatible project adapter; Hub chat tasks work in every project.

### Unreleased Supervisor V2 development

The feature/supervisor-v2 branch includes a shared local/ChatGPT advisory provider selection, improved recorded activity and reply visibility, and a user-operated independent ChatGPT review preview/import exchange. These development capabilities are not part of the released or installed version yet. The external ChatGPT mode does not invoke a local model and does not automatically connect to or send messages to a remote conversation. See docs/EXECUTION_SUPERVISOR.md and VALIDATION.md for exact behavior and limitations.

An optional, explicitly approved OpenAI API advisory request is also implemented on the V2 development branch. It requires a separately configured API credential and may incur charges; it is not a ChatGPT subscription connection. The manual separate-chat exchange remains available without this API credential. Both are advisory-only and neither is a verified automatic second-chat connection.

The V2 development branch also offers an existing-browser-tab selection for a saved ChatGPT conversation link, including Project routes. It avoids manual URL copying without inferring which opaque MCP session belongs to a browser tab. This feature remains unreleased pending deployment and live acceptance.

Deployment update: 0.32.0rc1 was activated through the official candidate update path, with 176 passing candidate tests and all 14 changed installed-file hashes verified. The development preview is active; final V2 acceptance and automatic second-chat feedback are still open. See VALIDATION.md.

0.32.0rc2 development preview adds approved MCP pull review handoff without copying the full evidence. It remains distinct from automatic remote supervision and delivery; see docs/EXECUTION_SUPERVISOR.md.

Integrated preview 0.32.0rc3 merges S1-S3 and completes the user-operated two-chat advisory exchange wiring; live acceptance remains pending.

### 0.32.0rc4 source candidate

Independent per-chat supervision, lifecycle controls and versioned step editing are implemented and published on feature/supervisor-v2. Shared automatic browser delivery remains serialized and separately authorized. See docs/EXECUTION_SUPERVISOR.md and VALIDATION.md. The installed version remains RC3 until the separately authorized Guard deployment completes.

### 0.32.0rc6 source candidate

Local supervision UI offers an explicit feedback-only browser connection without switching MCP to PLAY. See docs/EXECUTION_SUPERVISOR.md. Installation and live binding are separate from source acceptance.
### Protected feedback delivery (development source)

Stage 4.3 requires an independently recorded exact OwnerBroker consent and a separate one-use owner approval before an automatic status advisory enters the existing browser send path. The owner can review pending actions in the elevated Owner Permissions control. The approval is tied to the selected chat, task, reply, URL, connector and current revisions; revocation blocks delivery. The compatible Hub and protected OwnerBroker were installed on 2026-12-07 and the desktop opened successfully. Two-session delivery still needs the owner's acceptance test. The connector identity and consent-status MCP tools remain diagnostic and do not themselves authorize sending.


### Supervisor advisory profiles

Use MCP to list, save, delete and apply templates or select them when registering a supervisor. Custom guidance and optional review focus are advisory only. Resolve an existing linked ChatGPT conversation by its exact URL. Independent review requires the supported user-approved exchange.

## RC47 deployment receipt

[2026-12-10T15:56:34.669180+02:00] RC47 ACTIVE_VERIFIED ? update 5a833febf94946d58b98697291363eb0; source a7d52ac450a714c52c284875c355c17e8e6cc2c4; production-target candidate a5ee27820e3a4918992755c32871a264 revision 2. 12/12 tests passed in 12.83 seconds, source_changed empty; evidence test-1f0c8e611738470bab541da39c711e80.json. Six exact source/test files match installed candidate hashes and published source. Activation requested once, MCP disconnected with INVALID_ARGUMENT during transition, durable journal STARTING then ACTIVE_VERIFIED. Actual safe_mode_status and authenticated mcp_identity_probe confirmed RC47 and Production active. Full system health listed all services operational, no active tasks. Returned chat to normal and restored feature-worktree binding. Current connector tool catalog still cached: mcp_conversation_locator_test not yet exposed in this chat; user refresh required. Current-session native/catalog evidence previously passed in feature source, but the newly registered tool has not yet been invoked through live refreshed connector. Independent fresh-chat acceptance pending. Derived URL is not a directly observed canonical URL; no binding or authority granted. No dependency, permission or desktop-app changes. No Codex CLI or browser required for the diagnostic test; native ChatGPT app and synced local catalog are prerequisites.
