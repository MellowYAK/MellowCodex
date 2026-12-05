# SelfDevelop 0.30.0 deployment status — 2026-12-05

- Candidate `9c082a1d603b4f9cadc5daf56059e9c4`, revision 1, retains 210 passing tests. Feedback code was not rebuilt.
- `hub/guardian/control_plane.py` now distinguishes version-only `pyproject.toml` changes from dependency/environment changes. Focused control-plane tests: 10 passed. `requirements.lock.txt` and substantive `pyproject.toml` changes still require a separate environment.
- The patch-worker release gate in `hub/guardian/service.py` now applies the same version-only rule; its focused acceptance test passed (1/1). This subsequent source change has not been separately activated in the running Hub process.
- Independent control-plane update `09a5b5b76a5742bb95c2a88117dcad56` reached `ACTIVE_VERIFIED`. Hub and MCP Gateway returned HTTP 200, and the active source reports 0.30.0.
- Source publication: PR #2 branch `review/execution-supervisor-0.30.0` contains the gate fix and deployment evidence; the PR remains open. The active working copy is recorded on `codex/selfdevelop-deployment`. `main` has not yet incorporated the release.
- The independent supervisor copies its own update code before stopping services. It can replace Hub, MCP, SelfDevelop and Execution Supervisor source while preserving old file copies for rollback. A focused isolated self-replacement and rollback test passed (1/1); live self-replacement was not exercised here.
- The protected MellowGuard release remains a separate owner-installed component. Its standalone install/start scripts do not yet provide a single automatic, journaled release handover; the previous Guard update required an owner-approved pointer switch and official stop/start scripts. Dependency environment replacement and external feedback delivery are not verified by this release.

Next work: implement and validate a reusable owner-authorized Guard handover with journal and rollback; implement a separately prepared dependency environment update; run one end-to-end self-replacement cycle before claiming that all self-development components update autonomously.
