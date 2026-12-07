# Execution Supervisor V2 — Stage 4 handoff

Updated: 2026-12-07 (Asia/Jerusalem). Branch: `feature/supervisor-v2`. Stage 4.6 live scoped-status acceptance: **VERIFIED**. This document records the work performed through the MellowCodex MCP/Guard routes and the direct development work. Stage 5 has not started.

## Scope and trust boundary

Stage 4 added owner-controlled status consent and a bounded advisory route for one exact ChatGPT conversation. The connector's OAuth identity is not Windows owner identity. A protected OwnerBroker grant matches the local chat ID, exact ChatGPT URL and current connector fingerprint. It can be revoked and expires. Matching consent permits a read-only scoped status response; it does not authorize execution, a new model turn, or browser submission. Browser status delivery remains a separate explicit, one-use owner-approved action with its own receipt checks.

## Delivered stages and evidence

| Stage | Work and evidence | State |
| --- | --- | --- |
| 4.1 OwnerBroker | Protected persisted, revocable, status-only grant record in `owner_broker/OwnerBroker.cs`. Ordinary executor cannot mutate owner-only consent. Source milestone `4a25438`. | Delivered |
| 4.2 Remote owner verification | Independent Windows owner control UI, protected pipe and UAC checks; source milestone `a231005`. The protected OwnerBroker upgrade was later installed with interactive owner approval and matching Hub client pin; documented in `VALIDATION.md` and commit `9e61c05`. | Deployed |
| 4.3 MCP permission binding | Revalidated OAuth connector fingerprint, protected exact chat/URL comparison, separate one-use approval for browser status delivery, and send-time recheck. Source commits `3fa85b4`, `9f41572`, `2d18343`, `20dafca`. Guard candidate 24 passed 15/15; Hub update `3dcf5a6cfe0a4bf48b1ec8a4989a3fb4` reached `ACTIVE_VERIFIED`. A second ChatGPT session observed the same consent match without a new grant (`e628ca1`). | Verified for cross-session consent recognition |
| 4.4 Bridge and MCP | Existing bridge and gateway expose `execution_supervisor_authorized_status` with exact target checks and no automatic browser submission. Source commits `3d1b4ee`, `c2ea2d4`, `50a706b`, `93a8e95`, `934a648`. Guard candidate 27 `41d1cb20358f4c1f98e0408502b352ac` revision 27 passed 15/15; update `b3e4daadb8d3471daa2bda9a3b9427a7` became `ACTIVE_VERIFIED`. First live MCP call had `advisory=null` because the original objective was paused; it still proved authentication and pairing. | Deployed |
| 4.5 Guard gate and runtime | Existing update remained `ACTIVE_VERIFIED`; Hub, supervisor and observed health were true. Four installed Hub file hashes matched published source `934a648`. Focused integration run: 44/44, task `5315f219d1b44a94976e9848b56f1fd5`. Documented at `55544b9`. | Verified |
| 4.6 Live acceptance | Separate read-only two-step objective, first step reviewed, second left open. Protected owner consent granted for the exact test chat and current connector. A real ChatGPT MCP call returned a non-null advisory showing the first step verified and second pending, with no browser send or continuation. Evidence below. | Verified |

## Stage 4.6 exact live result

- ChatGPT conversation: `https://chatgpt.com/c/6b16a0bd-25b4-83ed-9aa4-b2c181d15a90`; local chat `d526736b91cb48cea4d35769b46bc68e`.
- Test task `d5daa062fdad4464b81aab7c82846766` used the existing local task runner to read only the first line of `docs/EXECUTION_SUPERVISOR.md`. Recorded action `08d63985f48a4963ab0a7b86a811bed7` returned exit code 0 and `# Execution Supervisor - 0.31.0`; task review marked it done. No test task read `VALIDATION.md`.
- The existing Supervisor registered two ordered read-only criteria, with `automatic_feedback=false`. Its local advisory classified the goal as incomplete and identified the second step as ready.
- In the exact ChatGPT conversation, `execution_supervisor_authorized_status(chat_id, expected_url)` returned `lifecycle=monitoring`, `revision=4`, `connector_authenticated=true`, `consent_matches=true`, `advisory_only=true`, `remote_sent=false`, `continuation_authorized=false`.
- The returned `advisory` was non-null: `classification=incomplete`, `verified_steps=[read-supervisor-title]`, `ready_step_ids=[read-validation-title]`, `missing_criteria=[read-validation-title:title-validation, final:final-validation-title]`, `goal_verified=false`. Advisory ID: `88e92bee797e85eec6246be75964b62359927810e20e7edfe2b0edbf4c001dbb`.
- A follow-up status read showed only the first local task, with the second criterion still pending and `recommend_send=false`. No second-step execution or automatic browser message occurred.

## Source and operational map

- Worktree: `E:\AI\worktrees\execution-supervisor-030`; active installation: `E:\AI\repos\local-agent-hub`.
- Protected owner implementation: `owner_broker/OwnerBroker.cs`, installed via the existing protected owner installer. Gateway and Bridge: `hub/mcp_gateway.py`, `hub/bridge_controller.py`, `hub/chatgpt_bridge.py`, `hub/app.py`. The existing Supervisor state/evidence logic is in `hub/agent_runtime_v2/supervisor_service.py`.
- Historical evidence and current usage: `VALIDATION.md`, `docs/SELFDEVELOP_030_STATUS.md`, `docs/EXECUTION_SUPERVISOR.md`. Do not infer the active version from historical source-milestone language in the latter; use the Guard journal and installed hashes when maintaining it.
- No code or protected installation was changed for Stage 4.6. No new Guard deployment was needed. The original paused objective `b9037c5b291c4bab961359ef19f2d9f3` remained untouched.

## Stage 5 starting point

Stage 4's scoped, owner-paired **read-only advisory** acceptance is complete. The test objective intentionally remains incomplete, with its second read pending; do not run it merely to close the product's Stage 4. Stage 5 may begin from this deployed baseline. Any future browser delivery or automatic continuation claim needs separate, exact owner authorization and its own live receipt; the Stage 4.6 MCP response makes neither claim. Preserve the protected owner checks, exact target binding, pending-action fencing, and Guard update gate.
