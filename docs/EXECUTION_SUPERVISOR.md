# Advanced Supervisor — MellowCodex

**Preserved baseline: RC35 (0.32.0rc35), 2026-12-09.** Canonical capability inventory, feedback reference, implementation history and deferred roadmap. **Simple Supervisor is the next development target**, sharing the existing engine without replacing or deleting Advanced Supervisor. Historical release status below is superseded by the RC35 checkpoint.

## Guard test compatibility repair - pending owner deployment

The isolated source runner now executes the original allowed test using pytest rather than unittest discovery. Both original regression tests and synthetic runner receipt tests passed. The independent test environment created for these source tests is not a new approved runtime or owner credential. The protected Guard install/handover procedure remains necessary, with the owner reviewing the source, selecting a trusted independent interpreter with locked dependencies, and preserving existing settings. The existing candidate and failed receipt are retained; re-test that candidate using a new explicit request after verified Guard activation. Do not alter the original failed receipt, use an unrelated test, or bypass the protected release gate. The broker and scoped two-session acceptance remain pending.


## Stage 4.3 owner-operated upgrade preparation

The Stage 4.3 source adds a separate one-use owner approval for each browser status advisory in the existing supervisor feedback lane. A protected consent match is only a prerequisite: the pending action binds chat, task, reply, URL, connector, supervisor revision, policy revision and protected consent revision. The full owner tier does not skip the separate approval, and consent is rechecked at send time. On 2026-12-07 Guard release `0.1.1-ca6bd0a3b6874b27`, Hub update `3dcf5a6cfe0a4bf48b1ec8a4989a3fb4` and the protected OwnerBroker bundle were activated through their official owner routes. The desktop opened and was visible with owned operational status. Real two-session owner consent and advisory delivery remain for the user's acceptance test; source and launch evidence do not prove that behavior.

The existing Install-PortableOwnerBroker.ps1 supports explicit Upgrade with ExpectedBundleSha256 and ExpectedCurrentSha256 (service, client, control order), and configured ExpectedUserSid. DryRun validates exact archive and installed baseline without changing services. Non-dry run requires the genuinely elevated configured owner and an interactive approval phrase. Existing policy/config/ACL are not overwritten. Backup remains in the protected installation for recovery. Fresh install still refuses overwrite.
The Hub source recognizes only the two exact reviewed client hashes, not an arbitrary installed binary. Deploy the compatible Hub through its supported release gate before the owner upgrades the broker; otherwise the old Hub will fail closed on the new binary. Guard health must be verified before activation. Live owner approval, real service restart, two-session authorization and dispatch remain unverified. No automatic continuation or execution authority is added.


## Stage 4.3 protected consent matching diagnostic

execution_supervisor_consent_status compares the current revalidated SDK connector fingerprint and supplied exact chat/URL against the protected broker consent record. The native data path returns only a minimal comparison result; the gateway revalidates identity after the call. This is a read-only diagnostic, not a credential, owner proof or dispatch authorization. The existing protected client pin and owner-only grant mutation/readback are preserved. Actual service integration and trusted authorization still require verification; no delivery path is enabled by this change.


## Stage 4.3 connector pairing source milestone

execution_supervisor_connector_identity is read-only and takes no arguments. It returns the fingerprint of the current revalidated OAuth grant, stable across refresh, with owner_identity_verified and dispatch_authorized both false. The fingerprint can be presented for independent owner review; it is not proof of owner consent or a bearer capability. Do not turn a caller-supplied fingerprint or mutable local OAuth record into delivery authority. Existing protected broker client hash verification and owner-only pipe checks remain unchanged. Trusted protected-service integration, live two-session consent acceptance and delivery are NOT_RUN.


## Stage 4.2 owner workflow source milestone

A native owner consent dialog has been implemented and compiled. It retains the existing UAC and protected owner pipe checks and can be used in an independently authenticated Windows desktop session without Qt. On the development machine RDP is enabled and TermService running; external connectivity and owner interaction have not been verified. No new network service was added. The dialog is not installed, does not grant consent automatically and does not yet establish MCP dispatch authority. Next: trusted connector identity presentation and bounded permission checking in the gateway, then existing supported integration and acceptance.


## Stage 4.1 native consent record - source milestone

The protected native control path has a separate persisted, revocable status-only consent record for an exact chat, URL and connector fingerprint. Default is no consent; the ordinary executor cannot grant, revoke or read owner-only records. Consent does not authorize dispatch or execution. Initial remote owner enrollment, an owner-facing workflow, verified identity binding, integration and live restart/delivery acceptance are still pending. See VALIDATION.md.


## Stage 4 continuation - connector identity and owner trust (2026-12-06)

RC16 remains the deployment baseline. The native OwnerBroker source is available under owner_broker/; its existing control pipe requires the configured elevated Windows owner. Existing OAuth subject and client identifiers represent a connector grant, not a verified Windows owner. The gateway now revalidates active grant identity. Do not accept an owner identity from tool parameters, a shared Hub key, or a writable OAuth store alone.
Persistent status-only consent must be independently owner-approved, bounded to the exact operation and target, revocable and checked at delivery. A remote approval path must preserve this independent owner trust boundary. Do not authorize feedback from connector identity alone or allow execution, replay, continuation after stop/refusal/limits or an override of approval gates. The existing Bridge and Playwright remain unchanged; live delivery is not verified.
The existing Guard update scope covers Hub/MCP, not the separately protected native broker installation. A native broker change requires its supported owner-authorized installer/update procedure and reviewed binary identity. No protected component update has been performed. See VALIDATION.md and the coordination board for evidence.



## Current release status - 2026-12-05

The 0.30.0 feedback implementation was published and installed; the subsequent 0.31.0 source release consolidates the activated deployment infrastructure and documentation. The tested feedback candidate passed 210 focused tests. The live installed version metadata is still 0.30.0. The Hub control-plane update and staged Guard handover reached ACTIVE_VERIFIED. This does not establish live external feedback acceptance.

The installed and published gateway sources define the five supervisor MCP operations: status, draft, review, start and configure. A connected ChatGPT session may still have an older tool catalog; use the supported connector refresh procedure when the new tools are absent. Do not treat a successful generic health call as proof of supervisor tool availability. The current source and runtime version need not be identical.

Local semantic drafting, local advisory review and optional automatic local annotations are implemented. Model proposals never register a plan or verify completion by themselves. External continuation still requires the exact saved conversation, explicit authorization and a fresh voluntary continuation signal. The remaining product acceptance is live shared GUI/MCP state and authorized feedback behavior; no arbitrary external model continuation is promised. See VALIDATION.md for actual evidence.

The development-delivery sections below retain historical context and do not describe the present deployment status.

The execution supervisor extends the existing MellowCodex feedback bridge and V2 plan repository. It does not create a second project index, grant owner permissions, or execute tasks by itself.

## Use

1. In the existing MCP conversation, mirror the actual human request using the stable conversation key and, only if supplied by the client or user, its exact ChatGPT conversation URL. A local chat ID is not a remote URL.
2. Call `execution_supervisor_status(chat_id)` to read the current supervision state. Use the mirrored request ID and existing task anchor when drafting or registering a plan. Register the original goal and ordered steps, each with mandatory, concrete recorded-tool-result acceptance criteria, and final acceptance criteria using `execution_supervisor_start`. The existing V2 plan store is authoritative. Generic success flags are not enough.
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

## Review context

The existing supervision status response also carries a bounded, advisory review context: currently actionable steps, missing mandatory acceptance criteria, recent task goals, repeated-read evidence across separate MCP tasks, and potential tool-class scope mismatches. These are review hints, not authorization or proof. The UI renders the next actions and loop hints. An ordinary incomplete prose reply is displayed as unfinished; it is not automatically retried. The existing feedback caller can use the context to advise the worker within the original objective.

### Candidate continuation — semantic evidence handoff

The existing director feedback lane includes a bounded, redacted supervisor review packet with objective identity, plan version, current supervision revision, recorded criterion evidence, remaining steps, and continuity reminders. Its contents are advisory; they cannot grant authorization, change the plan or verify completion. Mirrored MCP replies can produce local advisory status even without a browser URL. They do not establish browser idleness or permit external submission. A strict voluntary continuation packet, existing consent, exact conversation binding and a current reservation remain required for automatic feedback. The candidate changes are not yet release-verified. The existing start API still requires a validated V2 plan supplied by the calling assistant; no autonomous free-text plan generation has been verified.

The existing explicit ChatGPT consultation route also receives the supervisor review context when the exact conversation is bound and external feedback was explicitly enabled. It performs no additional dispatch; advice is fenced by supervisor revision and does not grant permission. The supervisor status dialog refreshes while open without replacing unsaved input. Ordinary natural-language MCP use is: mirror the human request, read the status, let the calling assistant propose ordered V2 criteria, and call the existing start tool; the user does not type JSON. The candidate now explicitly rejects final-evidence ID collisions and holds feedback on observed usage-limit, policy, approval or pause signals. Live product acceptance and final release remain pending.

## Development delivery — structured plan editor and evidence-bound advisory

The supervisor dialog now provides a structured plan editor rather than requiring the user to paste JSON. It preserves the selected original request, drafts ordered objectives from explicit numbered/bulleted lines (or keeps an unsplit free-form request), allows editing steps and concrete acceptance conditions, and submits the existing V2 start payload. It does not invent measurable evidence or automatically activate a draft. The calling assistant can register the same plan over the existing MCP start route; optional `expected.continuity_kind` values are `index` or `checkpoint` on explicit mandatory evidence criteria. Documentation reminders are tied to missing registered criteria, not to an assumed missing file. Local advisory status distinguishes active work, recorded blockers, repeated reads, possible scope mismatch, missing documentation, open criteria and evidence-verified completion. These classifications are observational, never a new authorization or an independent execution channel. Historical browser observations cannot authorize a new dispatch.

Validation status: revision 18 had 195/195 focused tests and a partially successful live QA (actual runner effects, pause, recorded completion, persisted readback; no voluntary external continuation receipt). Changes after revision 18 are implementation-only and have not been tested at the user's request. No final release, version bump, Git publication or Guard activation is claimed.

## Explicit semantic drafting (source delivery, untested)

A new **הכן טיוטה באמצעות המודל המקומי** button uses the existing Engine.chat structured-output path with an empty tool catalog, existing resource lock and configured inference settings. It proposes ordered deliverables, original constraints and concrete expected acceptance results from the selected saved human request. The response is editable and not registered or executed. Unknown result fields stay blank; the user reviews and supplies missing measurable criteria before the existing V2 start route can save the plan. Concurrent execution, a changed anchor/request, disabled local inference, or an unfinished existing objective prevent draft generation. The corresponding opt-in MCP tool is `execution_supervisor_draft`; ordinary direct MCP callers can still propose their own plan without local inference. No model is downloaded and no additional inference engine or external feedback transport is introduced.

Parallel MellowGuard OAuth work is excluded from this delivery. This candidate does not modify Guard, authentication lifetimes, release gates, or service startup. No new tests, deployment, or restarts were performed.

### Explicit semantic evidence review

The existing status screen also offers an explicitly requested local-model annotation of recorded evidence using `execution_supervisor_review` (same UI/MCP endpoint). It returns a bounded classification, explanation and optional reference to a ready plan step; it never executes that step. Evidence IDs must already exist in the supplied context. A fingerprint of the plan identity, task/action revisions, mirrored turn and supervisor boundary prevents stale annotations from becoming current. The reviewer has no tools, no remote transport, no authority over completion, no ability to enable feedback or alter budgets. Paused, busy, blocked or uncertain states remain subject to existing controls. The deterministic verifier remains authoritative. This is source-only implementation; neither the local inference path nor this revision has been exercised.

For ordinary non-packet browser replies, a bounded source-bound excerpt can be inspected by the explicit local reviewer. This is a display-only analysis: an ordinary or ambiguous reply cannot authorize any action, and the reviewer cannot propose a dispatchable step at that boundary. Actual policy, approval, rate-limit, user-stop and uncertain-effect states are not routed into model-guided continuation. No changes to automatic feedback authorization or transport were introduced by the local review route.

## Unified local advisory monitoring (development source)

The existing persisted objective settings now support `automatic_review` (off by default). When explicitly enabled, the existing supervisor monitor can record a tool-free local model annotation after new recorded local work at a clear idle boundary. It uses the same Engine, local inference configuration and resource lock; a durable attempt key prevents repeat inference on unchanged evidence or after restart. At most one automatic attempt per minute, 20 per objective, and a 20-second deadline apply. It does not run in response to external assistant replies, blocked or active work, pending actions, or a disabled local model. A manual review remains possible through the existing UI/MCP route. Review results remain advisory; they cannot execute anything, resume a task, alter permissions or authorize remote feedback. A current structured classification and known evidence IDs can accompany an explicitly requested, already-authorized consultation as data, never model prose in automatic messages. The automatic external-feedback authorization, transport and voluntary exact packet remain unchanged. An objective is final once all registered criteria and outstanding mandatory documentation obligations are satisfied; saving unchanged settings cannot implicitly resume a paused objective, and rebinding external feedback requires a fresh opt-in. Delivery after a concurrent stop preserves the stopped state.

The UI and both MCP start/configure tools use the same persisted `automatic_review` setting. It is independent of external automatic feedback. The status dialog shows the recorded automatic annotation attempt, the latest applicable review and any stale conversation binding. Settings saves transmit only changed fields so an unrelated preference edit cannot implicitly resume supervision or re-authorize the external target.

## V2 development checkpoint (not released)

A common advisory provider contract now separates the existing local semantic inference adapter from the supervisor's evidence, stale-result and persistence gates. The basic advisory provider reuses deterministic advice without loading a model. The existing review service still selects local inference; profile selection and external providers are future integration work. The fixture check is documented in VALIDATION.md. This source development does not change the installed 0.30.0 runtime or published 0.31.0 release.

V2 context milestone: the existing deterministic review context now includes an ordered plan summary and criterion states. The provider adapter adds schema version, evidence-basis and content digest. Raw top-level outputs and reply excerpts are excluded by default; the existing local adapter retains explicit excerpt support. A matching current basis and intact context are required to accept a review. Redaction is best effort, not authorization for export. External data sharing, API/browser profiles and UI/MCP selection remain unimplemented.

### ChatGPT-first V2 development milestone (unreleased)

The independent ChatGPT mode is an explicit advisory exchange, not a live remote connection. Select ChatGPT in the supervisor panel or via execution_supervisor_provider, optionally add review emphasis, generate a preview using execution_supervisor_external_preview, inspect and share it with a separate ChatGPT conversation, then import the structured reply using execution_supervisor_external_import only after human confirmation. The preview is bound to current evidence; unknown action references are filtered and stale or duplicate replies rejected. History is bounded and the same persisted settings are used by UI and MCP. ChatGPT mode does not load a local model for review.

Ordinary and Project ChatGPT URLs are now recognized and aliases cannot be owned by different local chats. A client URL-bearing key supplies the link without manual entry; a purely opaque MCP key still does not establish browser identity. Later mirrored assistant turns and local recorded inactivity and failures are visible for advisory review. Local inactivity is not proof that the remote chat stopped generating. The existing external send/permission boundaries are unchanged.

This milestone does not implement an automatic second-chat connection, authenticated remote review, or automatic delivery of review advice to the executor. Claude and DeepSeek are deferred at the user's request. See VALIDATION.md for fixture evidence and unverified live behavior.

The ChatGPT advisory provider also offers an optional direct OpenAI Responses API review, using execution_supervisor_external_api_review or the equivalent UI control. The user must inspect and explicitly approve the current preview and potential API charges. A separately configured OPENAI_API_KEY in the Hub service environment is required; do not paste keys into chat. Model defaults to gpt-4.1-mini and can be selected for each request. The adapter uses the fixed official endpoint, no tools, structured output and store=false. A request is journaled before transmission; refusals, uncertain outcomes, changed evidence and duplicate attempts are not automatically retried. Advice does not confer execution permission. This is distinct from the ChatGPT subscription or a connected second ChatGPT conversation. Live API and automatic second-chat transport remain unverified.

A user can now choose a conversation from existing ChatGPT tabs in the local browser without copying a URL. The exact selected tab and locator are rechecked before saving; existing ownership and active handoff restrictions remain. Ordinary and Project URL restoration uses the shared strict parser. This is a user-selected locator, not automatic discovery of an opaque MCP session, proof of a live remote review, or authorization to send messages. The installed runtime still needs release and acceptance.

ChatGPT review preview includes the current bounded mirrored reply excerpt and stable recorded local activity when available. The whole preview must be inspected before disclosure. A newer user turn invalidates old review evidence. Local activity does not prove remote generation state. No external automatic continuation follows from a review.

### Installed development preview 0.32.0rc1

The reviewed preview is now active in the installed Hub/MCP services, verified through official update fe3a92d04661446990b78a5e163e7d10, 176 passing candidate tests and exact 14-file installed hash verification. The new live HTTP routes are registered, and the previously rejected user-supplied Project conversation URL now saves. A saved URL does not connect or authorize sending. Existing local supervisor stays active; new external advisory paths are available locally. The existing external client tool catalog needs its normal supported refresh to expose the new functions. No full automatic second-chat reviewer or live feedback delivery is claimed. See VALIDATION.md.

## 0.32.0rc2 preview: independent MCP review handoff
Choose ChatGPT, prepare and inspect the preview, approve sharing, copy the short invitation into a separate authenticated ChatGPT MCP conversation. The new read-only external_mcp_fetch tool retrieves the exact approved current evidence for ten minutes. Review remains advisory and confirmed import is required. This is a user-initiated pull exchange, not an automatic remote chat session or worker execution grant.

### Integrated 0.32.0rc3 preview
Open an independent authenticated ChatGPT MCP conversation yourself. In the existing local supervision UI select ChatGPT, inspect the preview, approve sharing, and copy the invitation. The reviewer uses external_mcp_fetch then external_mcp_submit. Review the returned draft locally and explicitly confirm it. The confirmed current annotation is advisory only. Approval and confirmation require the existing same-origin browser session, not the MCP key. The preview does not prove a remote reviewer identity, delivery or a live connection. No local model or paid API required for this manual independent exchange. Live acceptance pending.

### 0.32.0rc4 — independent monitoring and lifecycle

Multiple different local chats can each register an independent supervision objective. The existing browser delivery lane remains exclusive; local monitoring does not require the browser. This does not add multiple simultaneous objectives within one chat or automatic remote reviewer sessions.

Use execution_supervisor_list (include_deleted optional), execution_supervisor_status for the selected current revision, then execution_supervisor_lifecycle with operation pause/resume/cancel/delete and explicit user_confirmed=true on the user's instruction. Delete is archival, not deletion of source, tasks or evidence. Unresolved feedback cannot be cancelled or deleted until reconciled. Closed objectives require a new objective rather than implicit resume.

For user-authorized step edits use execution_supervisor_edit_plan with the full revised plan, same task/goal/constraints/final criteria, version incremented by one, matching step versions and valid dependencies. Editing pauses monitoring and disables automatic feedback, and invalidates old review authorization. Resume recomputes progress from recorded evidence.

Hub endpoints: GET /api/execution-supervisors; POST /api/chats/{chat_id}/supervision/lifecycle; POST /api/chats/{chat_id}/supervision/plan-edit. The existing supervision dialog exposes these controls. The source candidate is not yet installed; refresh the connector after successful activation to discover the new tools.

### 0.32.0rc5 — feedback lane reservation

Supersedes RC4's configuration-time exclusive feedback lane. Multiple supervisors can independently configure automatic feedback; an actual pending reservation is globally exclusive. A missing receipt continues to fence the lane. When multiple supervisors opt in, the user must select and bind the desired browser conversation; the scheduler does not automatically switch between competing objectives. Existing authorization, exact URL, voluntarily requested continuation and delivery checks remain unchanged. Saving a URL does not establish a connection or authorize sending. No completion or live delivery is inferred from source acceptance.

### Feedback-only browser selection (next source candidate)

The local supervision dialog offers an explicit owner-operated connection to the saved MCP conversation. The bind-only route uses the existing authenticated local UI gate, checks the supervisor revision, exact URL and local mapping, and requires an idle, reconciled browser. It observes the exact ready conversation before returning a timestamped binding receipt. It does not switch transport to PLAY, enable feedback, send a message or change continuation requirements. Existing delivery consent and checks remain independent. This is source implementation; live browser acceptance remains pending.

### RC7 UI entrypoint

The supervision button is directly below New chat, not inside the collapsed tools menu. This fixes initialization after shell reparenting. Existing authenticated owner binding and delivery controls are unchanged.

### RC8 status-only advisory

After explicitly binding the MCP conversation, the owner can confirm one informational status advisory (verified step IDs and open criterion IDs) in the local supervisor dialog. It asks for acknowledgement only, does not execute work or grant continuation, and uses the existing browser sender and observed message receipt. Busy, blocked, changed and unresolved turns are not sent or retried. Automatic continuation gates remain unchanged; this is not a substitute for automatic feedback acceptance.

### RC9 MCP lifecycle restore

List including deleted, read the exact selected record and current revision, and call execution_supervisor_lifecycle with operation=restore only on explicit human instruction. The original plan and evidence remain intact. Restore leaves the record paused with automatic feedback and automatic review disabled. No new objective or work is created. Explicit resume and fresh opt-in are separate. Existing cancelled objectives and uncertain deliveries are not restored.

### RC10 compact proposal registration

After an explicit human request to create supervision, the MCP caller reads status, chooses the exact mirrored original request and existing anchor, and interprets natural language into ordered steps with concrete expected tool fields. Call execution_supervisor_register_proposal with steps (objective, criteria), completion criteria, original constraints and user_confirmed=true. The server generates IDs/dependencies and uses the saved request verbatim, then delegates to existing start validation. If exact required criteria are unknown, do not guess. No local inference, new task execution or remote delivery. The existing full-plan start remains supported.

### RC11 connection reconciliation

Use execution_supervisor_connection_status for the exact local chat. It distinguishes saved, missing, ambiguous, unbound, busy, unavailable and bound-target-present observations. It does not open or select tabs, read message bodies, enable feedback or establish send readiness. Existing authorized bindings are reusable; initial binding and any required reauthorization still use the existing owner-controlled flow. Multiple saved chats remain independent; the shared browser sender stays serialized.

### RC12 MCP advisory pull

During an existing authorized turn, execution_supervisor_pull_advisory returns current recorded criteria and classification as informational status, with a stable digest. On explicit user instruction to acknowledge the retrieved advisory, execution_supervisor_ack_advisory records the exact current revision and digest in the existing supervisor record. Acknowledgment is separate from browser delivery, does not grant continuation or approve work, and cannot prove task completion. No new polling loop, remote message, automatic dispatch or browser navigation. Existing automatic feedback authorization and receipt checks remain unchanged.

### RC13 target registry

execution_supervisor_connections lists saved identities and target observations for all registered supervisors in one snapshot. The original owner-controlled binding remains necessary; no new send, browser input or automatic tab switching. Automatic delivery receipts, owner-requested status receipts and MCP caller acknowledgments are separate. Historical receipt data does not grant delivery permission. The existing bridge rejects ambiguous targets and pending-message switches and selects only an exact saved URL when opening a saved conversation. Live cross-chat delivery remains unverified.

### RC14 native opening reliability

The supported PLAY setup refreshes its client transport after a native Qt tab open, reuses the returned inventory and retains the first observed exact target. Native IPC and inventory waits are bounded; failed setup records the phase. A failure does not authorize an additional tab, message, or continuation. Existing delivery and authorization checks remain unchanged. Live end-to-end setup and feedback acceptance remain open.

### RC15 bootstrap recovery boundary

A failed initial PLAY handshake is not task feedback. A missing task ID must not produce waiting_task or an automatic bootstrap draft submission. Invalid legacy task phases stop without clearing evidence. Bootstrap stages are reported separately from native browser readiness. Uncertain delivery still requires reconciliation in the original target; no new authority or automatic retry is granted.

### RC16 exact outbound identity

Persist target ID and desktop instance alongside outbound intent. Before submission, the original page, target, instance and URL must still match. Send stages distinguish viewport, composer fill, button wait, activation and receipt. An old uncertain bootstrap without a recorded target cannot be automatically reconciled by selecting a homepage. This is reliability hardening, not authorization to retry or continue work.

RC16 final candidate uses fresh observations before existing send actions, with the original acceptance tests preserved. Legacy uncertain attempts remain unresolved; do not replay them.

### Stage 4.4 ? scoped status advisory acceptance (source specification)

The scoped MCP read returns bounded recorded status for an authenticated connector with current verified owner pairing and the exact saved MCP conversation. It rechecks pairing and target before returning. It never submits a browser message, grants dispatch authority, starts a new turn, or authorizes continuation. An explicit authenticated owner UI confirmation is required for browser status delivery; idle observation does not submit messages.

Acceptance matrix for the new source behavior:

| Condition | Required result |
|---|---|
| Verified current pairing and exact chat/URL | Structured advisory, no remote send or continuation |
| Missing authentication, unverified broker, nonmatching/revoked/expired pairing | No advisory |
| Wrong chat or URL | No advisory or conflict |
| Browser request via MCP or without owner confirmation | Reject before sending |
| Wrong bound target or user draft | Reject before sending |
| Explicit owner action at clear idle boundary | Status only, exact target and observed receipt |
| Duplicate attempt for same reply | Reject, no repeated send |
| Periodic observation | No browser submission or continuation |

Source regressions: tests/test_supervisor_scoped_status.py. Existing identity and consent regressions remain unchanged. The original protected release suite remains unchanged. Its historical periodic dispatch expectation conflicts with the new no-periodic-submission requirement; release remains blocked until an independently authorized acceptance review resolves the contract. Source checks do not certify a Guard candidate, remote delivery, or an installed version.

## Stage 5 - independent local evidence monitoring (2026-12-07)

The existing Bridge watcher owns one independent local supervision coroutine. Engine jobs and a slow PLAY browser observation no longer suppress deterministic evidence updates. It is cancelled with the watcher. Periodic monitoring cannot submit browser messages or authorize work. Existing optional local review remains bounded and opt-in. A running task or unresolved effect/feedback receipt keeps completion unverified even when all criteria have evidence. Existing scoped MCP status, pause/stop, owner confirmation and exact-target controls are unchanged. Guard deployed the active-work review revision as `ACTIVE_VERIFIED`; see VALIDATION.md and the Guard journal for evidence.

## Stage 6: advisory profiles

MCP tools execution_supervisor_templates, execution_supervisor_template_save/delete and execution_supervisor_apply_profile manage reusable advisory settings. Built-ins: default, loops, implementation, quality, efficiency. Custom templates use revisions; ordered templates merge explicitly specified focus, then custom overrides win. Applied snapshots remain independent of subsequent template edits. Registration can choose templates, guidance, provider and an exact already-linked URL. Profiles affect optional advisory focus, not required evidence, permissions or execution. A separate remote ChatGPT session must be user-initiated; the existing approved review exchange remains in force.

The local automatic review lane observes completed evidence even while an execution task or PLAY remains active. It waits for a busy model resource and never uses the executor's task lock. A stale model result is discarded. During active work, review text cannot select a next execution step; structured current advice is available through MCP pull. This requires local inference to be enabled and automatic review to be opted in for the objective. Ordinary ChatGPT reviewer chat creation and unattended remote disclosure remain unsupported.

## Stage 6 - exact evidence binding

A supervisor criterion requires a concrete result or an exact recorded action/argument binding in addition to matching tool and result fields. Operational metadata (exit code, truncation, status, timing, artifact location) alone is insufficient. Use args_equals for exact recorded arguments, for example a file path or full shell command; source_task_id scopes the task and source_action_id scopes the precise action. These are exact comparisons, not semantic parsing of shell text. Each independent step owns a distinct action by default. Explicit sharing requires a named direct prerequisite (reuse_from_step), exact source_action_id and reuse_reason, plus a matching predicate. Dependency checks precede allocation. Final criteria can match evidence of verified steps, or an independent final action after all steps pass. Existing active weak plans fail closed during evidence evaluation; closed historical records are not rewritten.

### Remote owner and independent reviewer workflow
The worker must already be linked to its actual conversation. An explicitly user-requested reviewer can be created with execution_supervisor_reviewer_create, observed with execution_supervisor_reviewer_observe, using the existing signed-in browser via MCP. The fixed bootstrap grants no execution authority. Do not guess URLs or retry uncertain sends.
The protected native broker must be installed through an independently owner-approved compatible installation that preserves existing owner state, then the genuine owner enrolls an authenticator once through MellowOwnerControl.exe --remote-review. Never provide an authenticator secret or OTP to ChatGPT or an MCP tool. execution_supervisor_remote_owner_status reports readiness. execution_supervisor_remote_owner_request returns the exact operation preview and HTTPS approval URL. The owner opens that page, inspects the binding and enters a current OTP directly there. OAuth identity alone is not owner authorization. The exact share_review approval is distinct from confirm_review. After sharing is approved, execution_supervisor_reviewer_send delivers once; execution_supervisor_reviewer_collect observes the matching reply. Separate confirm_review owner approval is required before advisory acceptance. No approval grants execution, continuation, or general privileged control. Actual browser access/login and new tool discovery are runtime prerequisites, not assumed proof of success.

### RC17 reporting lifecycle
The existing monitor observes exact bound worker turns, correlates report identity with local task/action evidence, prepares a local review preview and collects an already-approved exact reviewer receipt. Explicit autonomous ChatGPT mode cannot close an objective without current deterministic criteria, a current observed report and an independently observed no-findings review confirmed by the owner on the exact submission. The model annotation alone is never completion or execution authority. Unknown generation is not idle. The current owner-requested status-only and protected share/confirm routes remain mandatory; a generic handoff does not authorize unattended new disclosure or status sends.

RC17 reporting lifecycle deployed on 2026-12-08 through Guard update 4babac05cf814a45be4e053227fbf1ed (ACTIVE_VERIFIED). Exact staged gate 10/10; installed version and health read back. New live two-chat acceptance is not asserted.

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

### Stage 9 browser-owned observation and lifecycle

The embedded browser owns exact target IDs, URLs and instance identity. Read-only linked activity observation no longer requires the selected Playwright page or a visible Qt window. Use `desktop_open(show=false)` for an authorized runtime launch, `direct_action` with `browser_navigate` (`new_tab`, `background`) for an explicit new tab, `browser_select_tab` (`show`) to display an observed target, `browser_act` (`reload`) with a fresh observation, and `browser_close_tabs` for exact permitted closure. Background open acknowledges the original native target even while its page is loading; never replay an uncertain open. These operations do not grant supervisor sharing or continuation authority. Windows sign-in and existing native owner policy still apply.

### Stage 10: identity exchange

Creation, observation and sync return `identity_exchange` with current reciprocal identities. When `worker_url_required`, obtain the actual worker URL from client metadata or the human, never from the local ID. `execution_supervisor_worker_connect` takes the exact worker URL, a stable request ID and explicit user authorization; it preserves the existing reviewer and opens/observes the existing worker without sending. When paired, the two identities are included in the normal digest-bound review preview before the protected owner approval. No identity exchange confers sharing, continuation or execution authority. Reload proof is a changed document generation on the original target and browser instance; a screenshot timeout is separate.

### Stage 10: MCP-only advisory transport (RC32)

For two already registered local MCP chats in the same project, use the existing manual ChatGPT review provider. The owner inspects the current preview in the local application and specifies the exact local reviewer chat ID in the existing MCP approval panel. The resulting private invitation contains the exact worker and reviewer IDs, review ID, context digest and short-lived capability. Share it privately with the selected reviewer, who calls `execution_supervisor_external_mcp_fetch` and `execution_supervisor_external_mcp_submit` with those fields in its own human-initiated turn. The owner inspects and confirms the returned draft in the existing UI. URLs are not required for this transport, and the local IDs alone are not authorization credentials. The browser-backed independent reviewer/OwnerBroker flow is unchanged. No automatic wakeup, continuation or dispatch occurs.

### Stage 11 / RC33: partial implementation and remaining goal

`execution_supervisor_provision` accepts `auto_reviewer` and a bounded `reviewer_instruction` for the exact saved original request/task. It persists intent and reports `capability_missing` on the current grant-only MCP adapter; no new provider turn is started. Owner-approved manual RC32 invitations have a delivery record and optional `execution_supervisor_external_mcp_ack` using the original private capability and fetched delivery ID. An ACK is not proof of remote conversation identity. Return delivery remains awaiting owner confirmation, then owner-confirmed without worker ACK. No automatic wakeup or continuation is authorized.

Remaining Stage 11 / future work: integrate an actual trusted per-request conversation context and officially supported addressed provider-turn interface; validate distinct role/task/plan bindings, preserve existing owner receipt requirements, implement exact-recipient inbox and worker ACK on that trusted transport, and verify cancellation/stop races and GUI readback. The final objective is one original human request, one independently authenticated reviewer, actual review and return receipt, and user-authorized continuation within the original task. If a protected approval or provider capability is unavailable, report the blocker rather than invent a receipt or circumvent it. Live two-chat acceptance is not established by this release.

### RC34: existing MCP workflow display
The existing workspace reads the canonical session/list projection and renders operation ID, local sender/recipient, outbound delivery and return delivery states separately. An owner-confirmed return is not a worker ACK. No new transport, permissions or automatic continuation. Authenticated per-conversation context and addressed provider turns remain unavailable.

### RC35: confirmed return receipt
The existing advisory pull exposes the exact confirmed return delivery ID; its existing ACK persists a caller receipt and updates the same review/history. The gateway requires a fresh same-grant pull. An OAuth grant and local ID are not authenticated per-conversation identity. Provider-addressed turns and remote worker identity remain unavailable; no automatic wakeup or execution.

## Advanced Supervisor — RC35 capability checkpoint and deferred roadmap (2026-12-09)

This checkpoint supersedes historical release-status statements above, but preserves the earlier design and evidence history. RC35 (0.32.0rc35) is the installed Hub/MCP baseline, Guard update 4114fc4d16574d009c64fb8d31830ed1 ACTIVE_VERIFIED, source e5fbaee498c928382798a69f7f826a3d23b2b978, deployment documentation 0e285f2c4a7c5873654e365d35216ca1ce8fb486. Source tests 17/17, exact Guard gate 11/11. The refreshed connector exposes external_mcp_ack. The installed loopback web UI was visually inspected in Hebrew; native desktop acceptance and live two-chat end-to-end acceptance remain outstanding.

### Existing capability inventory

| Area | Implemented capability | Evidence / limitation |
|---|---|---|
| Conversation persistence | Stable external conversation keys, mirrored human/assistant messages, local chat IDs, project association, saved URL and provider identity, candidate identity reports | Live sync observed; a saved URL or local ID alone does not authenticate the originating provider turn. |
| MCP task execution | Existing direct and SelfDevelop task runners, task status, action logs, progress, evidence and review records | Local task activity is observable; it is not equivalent to external model generation. |
| Planning | Original request binding, ordered V2 steps, dependencies, concrete acceptance predicates, final criteria, editable plan, optional local-model draft | Deterministic recorded evidence is authoritative; arbitrary prose is not completion proof. |
| Supervisor lifecycle | Independent records, persistent revision, pause/resume/cancel/archive/restore, stale evidence rejection, stop boundaries | Existing lifecycle and authorization gates remain mandatory. |
| Monitoring | Independent periodic local evidence watcher, idle grace, bounded feedback budgets, repeated reads, scope hints, missing criteria, documentation reminders | Timer infrastructure exists; silence alone is not a verified idle state. |
| Activity | Local task state and exact linked browser worker/reviewer observations, generating/idle/unknown, observed turn IDs, current report | Browser observation is separate from MCP transcript mirroring. Unknown generation is not idle. |
| Profiles | Built-in and custom advisory templates, revisioned snapshots, focus and guidance, local/ChatGPT provider choice | Profiles cannot grant permissions or change mandatory evidence. |
| Local review | Tool-free structured semantic review and opt-in bounded automatic local annotations | Current evidence only; no execution authority. |
| Independent review | Auto reviewer bootstrap, saved reviewer selection, exact URL/local-ID attachment, reciprocal identity projection | Actual reviewer creation observed historically; complete live exchange not established. |
| Embedded browser | Owned desktop launch, background tabs, exact target/instance inventory, observe/select/reload/close, receipt-aware delivery | Existing browser and owner gates; no blind replay of uncertain actions. |
| Protected sharing | Connector fingerprint, consent diagnostics, exact owner challenge, separate protected share/confirm operations | Owner authenticator enrolled, not an approval of any particular packet. |
| MCP advisory exchange | Same-project local recipient registration, private short-lived invitation, exact review ID/digest, fetch, submit, explicit recipient ACK | Manual owner-approved route; URLs not required. Local IDs are locators, not remote identity proof. |
| Return feedback | Confirmed advisory pull, stable advisory ID, exact return-delivery ID and same-grant caller ACK, persisted receipt/history | RC35; caller receipt is not authenticated worker identity or remote dispatch. |
| Structured status | Existing voluntary continuation JSON, status/report correlation, owner-requested status advisory and dedicated bounded status-only grant | No automatic permission from JSON, no unsolicited MCP turn. |
| UI | Shared supervisor workspace, list/session projections, activity, criteria, review receipts, localized English/Hebrew/Russian catalogs | Installed web panel observed; full native desktop and live delivery acceptance pending. |
| Release | Guard exact candidate, required tests, manifest-bound approval, service health, rollback and Git history | RC35 active; do not confuse deployment verification with functional acceptance of every feature. |

## Simple Supervisor — next implementation target (proposal, not implemented)

Preserve the advanced independent-review implementation for later development. Prefer reusing the existing monitor, transcript, task status, report parser, and status-only feedback lane rather than adding another engine. A simple monitor can retain the original natural-language mission and user-defined review criteria. It observes periodically (for example every 10–15 seconds), tracks the last observed assistant response, actual local task activity and, where available, exact browser generation/idle state. A configurable 60–120 second idle grace can identify a missing status report. Do not interpret the absence of MCP calls as idle, or interrupt an active generation. A missing or unknown observation remains unknown. A status question can be delivered only through the existing authorized exact-target status-only route at a clear idle boundary; otherwise show it locally for the user or return it on the next user-initiated MCP call.

Proposed status report schema for future simple mode (not the existing continuation protocol):
```json
{
  "mission_status": {
    "mission_id": "original-task-id",
    "status": "in_progress",
    "completed": [],
    "remaining": [],
    "blockers": [],
    "evidence_action_ids": []
  }
}
```
Status values: in_progress, mission_done, blocked, needs_input, uncertain. Normal human-readable responses may accompany the report. Validate schema, exact mission identity and freshness. A mission_done report is a self-report, not independently verified completion. Compare remaining deliverables, repeated actions and evidence against the original mission; display discrepancies. A status-only prompt can ask what is complete, what remains, whether the worker is blocked and whether it has departed from the original scope. Do not instruct a worker to disregard a stop, refusal, approval, usage limit or uncertain action. Do not send while generating, repeatedly prompt unchanged evidence, or automatically retry a failed/uncertain send. Use existing grants, bounded budgets, deduplication and stop controls. The simpler mode does not require an independent reviewer chat for routine status monitoring.

## Advanced Supervisor — deferred work

- Complete hybrid orchestration of existing MCP identity exchange, exact embedded-browser observation and authorized delivery. Do not treat the lack of a native MCP push primitive as absence of browser functionality.
- Establish trusted per-conversation caller identity where supported, exact recipient routing, genuine two-chat review/return receipts and worker acknowledgement.
- Preserve separate protected sharing and confirmation requirements; no authentication or authorization weakening.
- Verify live addressed delivery with two real sessions, idle/busy/unknown transitions, stop and cancellation races, and native desktop rendering.
- Complete the simple-monitor status schema/parser and user-facing configuration only when implementation is explicitly requested. Reuse existing code; do not duplicate timers, transport, review records or UI.
- Keep development completion separate from customer acceptance. No claim of full Stage 11 completion or automatic cross-chat wakeup is made.

This entry is documentation only; no runtime behavior, permissions, version, or deployment was changed.

## Advanced Supervisor — current feedback inventory

All existing modes must be retained. The source contracts were cross-checked against hub/mcp_gateway.py on the RC35 feature branch. This inventory supplements, rather than replaces, the historical capability table above.

| Feedback mode | Existing interface and capability | Boundary |
|---|---|---|
| Transcript mirroring | sync_conversation_message: human/assistant correspondence, stable conversation key and message IDs, saved URL and local project/chat identity. | Caller-driven; no token-level generation stream. |
| Task feedback | Existing task status, action logs, task guidance and review, tool results and available visual artifacts; direct and SelfDevelop execution records. | Local activity is not proof of remote generation or idle state. |
| Visual feedback | visual_feedback_settings: optional visual guidance, smart/continuous policies, connected browser consultation. | Browser route requires connected signed-in tab; MCP is request/response. |
| Conversation memory feedback | conversation_memory_feedback_settings (auto/browser/mcp), conversation_memory_review_request, conversation_memory_review_status, conversation_memory_reviews, conversation_memory_review_reply. Source-bound claims, confirmed/contradicted/unavailable verdicts, context availability, evidence and deduplicated reviews stored separately from history. | Disabled by default; no fabricated context or unsolicited MCP turn. |
| Deterministic supervision | Independent watcher; original objective, verified/open criteria, ready steps, repeated-read evidence, scope hints, continuity reminders and completion reporting. | Recorded evidence, not execution authority. |
| Semantic feedback | execution_supervisor_review, execution_supervisor_review_now, bounded opt-in automatic local annotations, profiles and guidance. | Tool-free reviewer; stale results rejected. |
| Browser consultation | Existing exact-linked ChatGPT feedback lane and bounded supervisor review context. | Context projection alone does not dispatch a turn. |
| MCP advisory pull and ACK | execution_supervisor_pull_advisory, execution_supervisor_ack_advisory: current structured status, stable advisory ID, persisted receipt and RC35 fresh same-grant observation check. | Caller acknowledgment, not remote identity proof. |
| Scoped status | execution_supervisor_connector_identity, execution_supervisor_consent_status, execution_supervisor_authorized_status: exact saved chat/URL and protected pairing diagnostics. | Status only; no dispatch authority. |
| Browser status feedback | Existing owner-operated exact target binding, informational status advisory and separately observed receipt; bounded opt-in automatic status-only requests (RC20). | Current grant, exact idle observation, budgets and no unresolved effect. |
| Browser continuation feedback | Existing voluntary supervisor_status JSON (task_id, plan_version, ready_for_continuation); original goal, missing criteria and optional continuity reminders; shared reserved lane. | Existing authorization and exact idle turn; never override stop, refusal, approval or limits. |
| Manual external review | execution_supervisor_external_preview and execution_supervisor_external_import: exact review ID, digest, classification, explanation, next-step and evidence IDs. | Human inspection/confirmation; advisory only. |
| Official API review | execution_supervisor_external_api_review: one tool-free Responses API review with structured output. | Configured API key, explicit exact-preview disclosure and charge approval required; runtime availability not verified. |
| Independent browser reviewer | execution_supervisor_reviewer_create (auto/saved/manual), worker_connect, reviewer_observe, remote_owner_request, reviewer_send, reviewer_collect; protected share and confirm operations; approved packet scheduler (RC21). | Actual reviewer bootstrap historically observed, full live exchange unverified. |
| Independent MCP reviewer | execution_supervisor_external_mcp_fetch, execution_supervisor_external_mcp_ack, execution_supervisor_external_mcp_submit: same-project recipient, private capability, review/digest and delivery ID. | Owner-approved manual exchange, no native MCP push. |
| Confirmed return | RC35 existing advisory pull/ACK persists exact return ID and caller receipt in review/history; distinguishes pending, received, owner-confirmed and caller-acknowledged. | Not authenticated remote worker receipt or automatic continuation. |
| Connections | chatgpt_conversation_connection (PLAY/MCP), execution_supervisor_connections, connection_status, session_status, resolve_target, reciprocal identity and native browser target management. | Saved URL is not consent or live connection. |
| Scheduling and recovery | Independent watcher, idle grace, max_no_progress, max_feedback, opt-in review/feedback, shared lane reservation, revisions, digests, stable request IDs, receipts, lifecycle and reconciliation. | No blind retry, uncertain send replay or bypass of stop. |

### Existing JSON contracts to retain

The current voluntary continuation protocol is `{"supervisor_status":{"task_id":"<task>","plan_version":1,"status":"ready_for_continuation"}}`. The external review protocol correlates review_id/context_digest and a structured advisory review; MCP receipts correlate exact advisory/delivery IDs. Memory review has its own source-bound verdict protocol. None of these is a completion certificate or permission grant. Simple Supervisor's proposed mission_status schema is separate and must not break existing callers.

## Simple Supervisor — next build plan

**Priority:** next implementation workstream. **Status:** planned, not implemented by this documentation change. Preserve RC35 Advanced Supervisor and shared feedback behavior. Do not launch a separate reviewer chat for ordinary status monitoring.

1. **Mission registration:** reuse original mirrored user request, task identity and persistence; store selected Simple mode, user-defined review instructions and explicit deliverables from the original request. Preserve Advanced as an independent mode; migrate existing records compatibly.
2. **Report contract:** reuse existing structured report intake, validation and revision handling. Define a versioned mission_status JSON with mission/task identity, status, completed, remaining, blockers and evidence IDs. Allow a normal-language answer alongside JSON. Reject malformed, stale, wrong-mission and duplicate reports; distinguish self-reported completion from verified completion.
3. **Activity and timer:** reuse one existing watcher; proposed defaults 15-second observation interval and 120-second idle grace (configurable). Track last assistant reply, local active task, exact browser generation/idle/unknown, report freshness and last progress. MCP silence alone is unknown, not idle. No extra scheduler, busy loop or concurrent unsolicited request.
4. **Status question:** when an exact idle boundary and current status-only authorization exist, reuse the existing feedback lane to ask the user-configured status questions, correlate the reply and parse the JSON. If the target is busy, unknown, disconnected or not authorized, wait or display the question locally for the user/next authorized MCP turn. No injection during generation.
5. **Progress assessment:** compare the original deliverables and user-defined constraints with the latest report and recorded actions. Surface missing items, repeated work, scope drift, no-progress and blockers. Distinguish reported from verified facts; a model's mission_done alone is not proof.
6. **Lifecycle and feedback:** reuse existing delivery receipts, deduplication, feedback budgets and pause/stop/cancel handling. Advisory feedback may identify remaining work; any actual continuation must follow the existing authorization and voluntary continuation boundaries. Do not override refusals, usage limits, approval requirements or uncertain effects.
7. **UI integration:** add Simple/Advanced mode selection in the existing supervisor workspace, with timer, user review instructions, status, last observation/report, missing items, loop warnings and receipt history. Use EN/HE/RU translation keys, no hardcoded labels. Keep existing Advanced panels and actions available.
8. **Delivery:** implement and integrate the complete scoped feature, run focused checks of reporting, idle/unknown handling, deduplication, stop and mode compatibility, then use the existing Guard build/deployment gate and publish source, changelog, validation and limitations to GitHub. Customer acceptance is separate.

### Example mission

A user asks in free text for a green football club website with 33 player images, a ball-in-goal animation and an administration panel supporting registration. The original request remains authoritative. A report listing the first three deliverables as complete and animation/admin as remaining is incomplete; the monitor displays the missing deliverables and, at an eligible idle boundary, asks for a status update using the configured questions. If a user stops the task or an approval is required, the monitor does not attempt to restart it.

### Expected product outcome

One original request, one worker, one lightweight local monitor, normal-language replies plus structured reports, observable progress and bounded status feedback. No extra AI reviewer is required. The advanced independent-review roadmap remains deferred for future work, not deleted or superseded. Default timer values are design proposals, not installed settings.

**Documentation-only change:** no code, runtime settings, permissions, version, deployment or live feedback behavior changed.
