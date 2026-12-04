# MellowCodex — mandatory cross-chat Handoff protocol

Verified runtime: bad74bf1fef57c88c0341d8d324c2b36e651d51f. Native Handoff is a central MellowCodex feature for any project. A text summary alone does not transfer ownership.

## Outgoing director
1. Use the existing persistent source chat, list_projects_and_chats and get_chat. Identify the actual destination chat in the same project; create it only if absent, with its own stable conversation key.
2. Inspect exact existing task IDs, revisions, states and pending actions. Finish active writes and reconcile uncertain effects. Never cancel work merely to transfer it.
3. Write a complete handoff: user goal and scope, project and source paths, source/destination chat IDs, current branch/commit, existing task IDs and states, completed work and verified evidence, outstanding steps in order, relevant files, constraints, known blockers, and exact next action.
4. For native Hub task IDs call task_handoff_prepare(source_chat,target_chat,task_ids,backend="hub"). Require state=prepared. Pass the actual handoff_id and capability token privately to the intended destination, never to Git or shared resources. Stop changing the prepared scope.
5. If the recipient changes or token is lost, use task_handoff_cancel before acceptance and prepare again.

## Incoming director
1. Connect to the same MCP service and identify the intended destination local chat. Do not create a duplicate chat or impersonate the source.
2. Read the full handoff and relevant project documents. Call task_handoff_accept with exact source_chat,target_chat,handoff_id,token,backend from prepare. Require accepted and can_continue=true.
3. Verify task IDs and ownership via get_chat and get_task. Preserve history, results and revisions. Continue existing work using the appropriate supported lifecycle operation; completed tasks are evidence, not runnable tasks.
4. Do not recreate tasks, delete locks, edit ownership databases, bypass active writers or blindly replay uncertain actions. Resolve the precise blocker using the supported mechanism. Accepted retries are idempotent while destination owns the scope; native preparations expire after 24 hours.
5. Finish remaining steps in order; update progress and verify actual effects before declaring completion.

## Boundaries and execution
Native Hub ownership works independently of the product. Independent external task registries require an already trusted compatible adapter; never claim native transfer changes those registries. No product-specific adapter was installed by this release. If task IDs are external, use the verified registered backend, not hub.
Typed read_file/list_files can run in a bounded concurrent lane. Shell/writes retain serialization. direct_action returns a durable admission receipt; poll get_task, inspect evidence, then task_review where required. Admission is not completion. No repeated unchanged probes or duplicate task submissions.

## Handoff template
Project / objective / scope:
Source chat / destination chat:
Git branch / commit / working tree:
Current task IDs / states / revisions:
Completed steps / actual evidence:
Remaining steps in order:
Relevant paths / constraints:
Blockers and exact next action:
Ownership backend / handoff_id / prepare or accept state:
Capability token: private delivery only, never in shared resource.

## Verified release
Earlier fixes: 24012ae; final receipt fix: bad74bf. Guard ACTIVE_VERIFIED. External MCP prepare/cancel/accept/idempotent retry and destination continuation verified using QA tasks; 18 and 15 focused tests passed in respective revisions. No real product task was transferred in QA.
