# Simple Supervisor / Stage 12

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
