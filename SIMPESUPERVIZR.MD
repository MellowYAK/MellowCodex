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

﻿# Simple Supervisor / Stage 12

Goal: Simple Supervisor in existing MellowCodex, existing watcher/store, MCP and browser status reports, localized UI, build/deploy and publish to feature/supervisor-v2 with changelog.
Do not restart completed work. Update this file after each completed work unit with actual results, blockers, next action and release/commit IDs.

## Checkpoint 2026-12-09T12:24:40.7514781+02:00
Installed runtime last observed 0.32.0rc35; new release not yet verified. Focused English workspace fixture passed (1 passed). HEAD: eb0bb66b4007d11e1c0c799501581eaec933c6c8

Source status:
 M hub/agent_runtime_v2/supervisor_advisor.py
 M hub/agent_runtime_v2/supervisor_chatgpt.py
 M hub/agent_runtime_v2/supervisor_service.py
 M hub/agent_runtime_v2/supervisor_sessions.py
 M hub/app.py
 M hub/bridge_controller.py
 M hub/chatgpt_bridge.py
 M hub/locales/en.json
 M hub/locales/he.json
 M hub/locales/ru.json
 M hub/mcp_gateway.py
 M hub/static/supervision.js
 M tests/test_supervisor_stage5_monitoring.py
 M tests/test_supervisor_workspace_ui.py
?? hub/agent_runtime_v2/supervisor_simple.py

Diff:
 hub/agent_runtime_v2/supervisor_advisor.py  |  1 +
 hub/agent_runtime_v2/supervisor_chatgpt.py  |  1 +
 hub/agent_runtime_v2/supervisor_service.py  | 54 +++++++++++++++++++++++----
 hub/agent_runtime_v2/supervisor_sessions.py |  9 +++++
 hub/app.py                                  | 22 ++++++++++-
 hub/bridge_controller.py                    | 18 ++++++++-
 hub/chatgpt_bridge.py                       |  2 +-
 hub/locales/en.json                         | 52 +++++++++++++++++++++++++-
 hub/locales/he.json                         | 52 +++++++++++++++++++++++++-
 hub/locales/ru.json                         | 52 +++++++++++++++++++++++++-
 hub/mcp_gateway.py                          | 18 ++++-----
 hub/static/supervision.js                   | 58 +++++++++++++++++++++++++++--
 tests/test_supervisor_stage5_monitoring.py  | 44 ++++++++++++++++++++++
 tests/test_supervisor_workspace_ui.py       |  2 +-
 14 files changed, 354 insertions(+), 31 deletions(-)

Next: inspect release metadata and outstanding integration, version/build, Guard deployment, Git publication and runtime readback.

## RC36 release preparation 2026-12-09T12:26:04.0337942+02:00
Version metadata and changelog updated. Focused pytest exit: 0. Next: fix any failures, commit scoped changes, Guard stage/deploy, push, readback.

## Source ready 2026-12-09T12:26:46.9861189+02:00
Compileall passed; 20 focused supervisor monitoring/workspace tests passed. Deployment still pending Guard. Next: stage exact RC36 runtime files, mandatory Guard check, activate, verify version and update this file.

## Deployment checkpoint 2026-12-09T12:29:42.9273722+02:00
Source published 33fb1f632f9b53aa7f20301b8e4a9e18a228067e; 20 tests passed. Guard exact patch call returned INVALID_ARGUMENT, no activation observed. Next: inspect supported candidate staging limits and retry only via Guard.

## Deployment completed / 0.32.0rc36

Source commit: 33fb1f632f9b53aa7f20301b8e4a9e18a228067e (published feature/supervisor-v2).
Implemented: Simple mode on existing supervisor record and watcher; original request and deliverables, configurable polling/idle and questions, strict mission_status JSON, correlated MCP/browser report intake, reported vs verified evidence, repeated-action indicators, status-only advisories, localized workspace EN/HE/RU. Advanced remains supported. No new execution authority or independent reviewer in Simple.
Build: compileall passed; 20 source monitoring/workspace tests passed. Guard has a 12-file bound; first exact candidate 590aaf5820e540f4964ca7d02ee9be30 revision 85 (3 locales, 16 tests passed), update 336b52c052224c35b73c90b946ec6b4d ACTIVE_VERIFIED. Second exact candidate 8f6c52a887ef4798b62883261c2b22c2 revision 86 (11 runtime files and one test, 17 tests passed), update 816d07995105429d96d6c369e6a52548 ACTIVE_VERIFIED. MCP readback confirmed runtime_version 0.32.0rc36. Initial oversized staging and 90-second test request rejected; corrected using supported limits. No Guard policy change.
Development release deployed; customer acceptance pending. Native desktop visual acceptance and actual independent live cross-chat report exchange not verified. Installed Hub/MCP runtime updated; no new installer or dependency upgrade. Source pyproject and workspace UI test changes published, not part of installed runtime patch.
Next: resume from this deployed baseline, not RC35. User acceptance of Simple setup/report/status flow; address concrete defects if reported. Later stages: live cross-chat exchange and addressed provider turn only through supported existing transport and authorization, improve report correlation and evidence as required. Do not repeat completed build or deployment.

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
