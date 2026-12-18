# Stage 18 - Stable MCP conversation correlation (RC46)

Status: SOURCE_VERIFIED / PACKAGE_PENDING / NOT_DEPLOYED. Base RC45 active; feature/supervisor-v2 471207cef1bef0cb76146d010cf04eb365b8d6ce. Scope authorized: complete automatic mobile conversation correlation, preserve canonical URL binding if actually available, and make Simple Supervisor completion evidence consistent after later unrelated work.

## Research and live baseline
- https://developers.openai.com/plugins/reference : openai/session is an anonymized conversation identifier for correlating calls within the same ChatGPT session; openai/subject is anonymized user identifier. Neither is canonical URL or authorization. userAgent is best-effort, not authentication. No documented conversion to a private ChatGPT URL found.
- https://developers.openai.com/plugins/build/mcp-events : events require subscription support; ordinary mobile chat is not documented as supported. No event dispatch added.
- https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt : shared links are different from private canonical URLs; no sharing enabled or used.
- Two real mobile probes (stage 17 and stage 18) returned matching session fingerprints and subject presence. Canonical URL remains absent. Do not record private identifiers in Git. Same conversation across mobile/web not tested.
- Existing live Simple Supervisor eventually reached done with two verified deliverables, but recent-action window subsequently hides older reported evidence. Preserve exact reviewed action evidence, not a global scan or authorization override.

## Acceptance
- Gateway derives a scoped opaque digest from current authenticated connector and inbound OpenAI session/subject; never raw values or tool-supplied authority. Persist correlation in existing chat DB. Existing key and project fences remain; collision rejects; no guessed URL or public sharing. Recover existing chat when the same correlated request omits its key; known URL remains separate and uses existing binding checks. Missing metadata retains legacy behavior.
- Simple Supervisor reports MCP correlation separately from canonical URL and preserves actual referenced evidence across unrelated later tasks; no automatic remote sends, permission changes or browser requirements weakened.
- Focused regression tests, authorized isolated update and live same-chat correlation/recovery verification. Cross-device stability and private URL retrieval remain explicit external prerequisites if absent. No fabricated customer acceptance.

Next: implement in existing gateway/conversations/endpoint and Simple projections; verify in isolated candidate.
2026-12-10T11:35:31.3281202+02:00 STARTED - research and live baseline recorded.

2026-12-10T11:43:24.414353+02:00 COMPLETED - source integration written, including exact historical evidence, version RC46. Next: focused regression tests.

2026-12-10T11:44:33.595585+02:00 STARTED - four focused regression tests written; verifying session scope, collision and project fences, real endpoint recovery and saved URL, historic evidence. Next: test run.

2026-12-10T11:45:37.911397+02:00 COMPLETED - Stage 18 RC46: The authenticated MCP gateway derives a scoped SHA-256 correlation from the verified connector grant and inbound OpenAI subject/session. Existing chat database stores only the scoped digest and chat reference. The same session can recover its existing local chat without a model-supplied conversation key; conflicting chat, project, session and URL associations are rejected. Legacy callers without metadata retain their existing key workflow. Private conversation URLs remain separate and use existing locator validation; no URL is generated from a digest, no sharing or authorization is granted. Simple Supervisor projects MCP correlation separately from URL verification. Explicit reported action IDs are resolved within the same local chat and objective/report timestamps, so historical verified evidence remains visible after unrelated work. Existing local and browser completion gates remain unchanged. Source validation: 9 focused tests passed in 6.45 s, including four Stage 18 tests and previous Stage 16/17 tests. Prior Stage 17 identified two stale legacy test fixtures; no broader suite claim. RC45 active at source-validation time, RC46 package and live correlation not yet verified. Mobile/web equivalence and direct private URL retrieval remain unverified.
Next: exact production-target candidate, tests and authorized live installation.
