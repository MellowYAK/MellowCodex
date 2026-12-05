# Execution Supervisor (opt-in pilot on the existing 0.29.1 runtime)

The execution supervisor extends the existing MellowCodex feedback bridge and V2 plan repository. It does not create a second project index, grant owner permissions, or execute tasks by itself.

## Use

1. In the existing MCP conversation, mirror the actual human request using the stable conversation key and, only if supplied by the client or user, its exact ChatGPT conversation URL. A local chat ID is not a remote URL.
2. Call `execution_supervisor_status` for the mirrored request ID and an existing task anchor. Register the original goal and ordered steps, each with mandatory, concrete recorded-tool-result acceptance criteria, and final acceptance criteria using `execution_supervisor_start`. The existing V2 plan store is authoritative. Generic success flags are not enough.
3. In the local Hub sidebar, open **פיקוח ביצוע** to view the goal, verified steps, remaining criteria, receipt state, and configure the existing supervisor. The same settings are accessible with `execution_supervisor_configure`. Default idle grace is 30 seconds, with at most 3 feedback attempts without progress and 20 overall; the supervisor is opt-in and automatic external feedback is OFF by default.
4. Automatic feedback requires explicit user authorization for the saved exact URL, a verified idle assistant turn responding to the original user request or a confirmed supervisor receipt, no pending effects, no user draft, and this strict voluntary continuation packet:

```json
{"supervisor_status":{"task_id":"<plan task ID>","plan_version":1,"status":"ready_for_continuation"}}
```

The packet is appropriate only when ordinary authorized work remains possible and the assistant voluntarily needs another turn. It must not be used after a refusal, policy/permission block, approval requirement, uncertain action, or tool failure. A plain-text answer is not an affirmative continuation signal. Silence alone is not proof of a stopped chat. The existing feedback browser lane is reused; MCP does not push unsolicited messages. No other conversation is substituted.

The monitor evaluates immutable recorded tool results and matching review evidence against the registered plan. It reuses the existing redundant-read detector and includes original scope, remaining criteria, and optional index/Handoff reminders. It stops once mandatory criteria are verified, or waits on a real blocker. Stop pauses supervision. An uncertain delivery is preserved, not automatically replayed; investigate the existing receipt/draft before resuming. The ordinary PLAY recovery mechanism cannot submit a supervisor draft. A changed conversation URL requires a fresh explicit opt-in. One supervisor may use the shared feedback browser at a time.

## Current limits

This is a bounded pilot, not a semantic autonomous project manager. It does not infer arbitrary completion from prose, automatically split a broad goal without a registered plan, verify live filesystem state from historical results, or guarantee that an external model will continue. Index/Handoff reminders are guidance; actual compliance requires concrete acceptance evidence. Browser sending has isolated fixture coverage, not a real external ChatGPT end-to-end acceptance. The feature does not weaken existing permissions, approval, safety, task ownership, or stop controls.

## Verification

Focused tests exercise V2 acceptance, durable SQLite state, strict conversation binding, receipt deduplication, pause/resume boundaries, actual completion from reviewed recorded effects, and the existing bridge lane with a simulated external browser. Release verification is recorded in the SelfDevelop candidate test journal. Do not interpret fixture tests as live browser acceptance.
