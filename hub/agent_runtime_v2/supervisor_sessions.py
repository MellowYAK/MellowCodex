"""Read-only session projection from the existing supervisor and chat stores.

This is a view, not a second source of truth or a remote-session creator.
"""
from __future__ import annotations

import hashlib

from ..bridge_transcript import BridgeTranscript, IDENTITY_PROMPT


def provider_capabilities(provider: str) -> dict:
    if provider == "chatgpt":
        return dict(can_create_session=True, can_attach_existing_session=True,
                    can_review=True, can_deliver_advisory=False,
                    requires_user_initiation=True, requires_owner_confirmation=True)
    if provider == "local":
        return dict(can_create_session=True, can_attach_existing_session=False,
                    can_review=True, can_deliver_advisory=False,
                    requires_user_initiation=False, requires_owner_confirmation=False)
    raise ValueError("Unknown supervisor provider")


def session_status(service, chat_id: str) -> dict:
    state = service.read(chat_id)
    if not state.get("revision"):
        return dict(worker_chat_id=chat_id, connection_state="not_configured",
                    lifecycle_state="not_configured", revision=0)
    plan = service.plan(state)
    connection = BridgeTranscript(service.store).connection(chat_id)
    provider = state.get("review_provider", "local")
    url = connection.get("url")
    # The stable ID labels this supervision record. It is not a remote chat ID.
    supervisor_id = hashlib.sha256((chat_id + ":" + plan.task_id).encode()).hexdigest()[:32]
    external = state.get("semantic_review") or {}
    activity = (state.get("review_context") or {}).get("local_activity") or {}
    local_reviewer_id=("local-"+supervisor_id) if provider=="local" else None
    remote_reviewer=state.get("reviewer_session") or {}
    remote_created=bool(provider=="chatgpt" and remote_reviewer.get("remote_session_created")
                        and remote_reviewer.get("objective_id")==plan.task_id
                        and remote_reviewer.get("plan_version")==plan.version
                        and remote_reviewer.get("reviewer_url")
                        and BridgeTranscript(service.store).remote(remote_reviewer.get("reviewer_chat_id"))==remote_reviewer["reviewer_url"])
    remote_observed=bool(provider=="chatgpt" and remote_reviewer.get("phase")=="ready"
                        and remote_reviewer.get("objective_id")==plan.task_id
                        and remote_reviewer.get("plan_version")==plan.version
                        and remote_reviewer.get("reviewer_chat_id")!=chat_id
                        and remote_reviewer.get("reviewer_url")
                        and BridgeTranscript(service.store).remote(remote_reviewer.get("reviewer_chat_id"))==remote_reviewer["reviewer_url"]
                        and BridgeTranscript(service.store).local(remote_reviewer["reviewer_url"])==remote_reviewer.get("reviewer_chat_id")
                        and remote_reviewer.get("last_user_id") and remote_reviewer.get("last_reply_id")
                        and (remote_created or remote_reviewer.get("attachment_observed") is True))
    # Expose the existing exchange checkpoint so another authorized MCP
    # client can discover it without a human copying identifiers or packets.
    # No prompt or review text is included here; fetch still requires the
    # separately approved invitation and current evidence.
    pending=state.get("external_review_pending") or {}
    grant=pending.get("mcp_handoff") or {}
    submission=pending.get("mcp_submission") or {}
    exchange=None
    if provider=="chatgpt" and pending:
        from .supervisor_advisor import basis
        from ..store import Conflict
        import time
        try:
            _,_,_,digest=basis(service,chat_id)
            current=bool(state.get("enabled") and not state.get("pending_feedback")
                         and pending.get("basis")==digest)
        except (Conflict,ValueError,KeyError):
            current=False
        approved=(current and grant.get("review_id")==pending.get("review_id")
                  and grant.get("context_digest")==pending.get("context_digest")
                  and grant.get("expires_at",0)>time.time())
        phase=("stale" if not current else "awaiting_owner_confirmation" if submission
               else "approved_for_fetch" if approved else "awaiting_owner_approval")
        exchange=dict(review_id=pending.get("review_id"),context_digest=pending.get("context_digest"),
                      state=phase,expires_at=grant.get("expires_at"),
                      submission_id=submission.get("submission_id"),
                      owner_confirmation_required=True,advisory_only=True,
                      remote_sent=False,continuation_authorized=False)
    return dict(supervisor_id=supervisor_id, worker_chat_id=chat_id,
                worker_chat_url=url,
                worker_identity=BridgeTranscript(service.store).identity_status(chat_id),
                worker_identity_prompt=IDENTITY_PROMPT if not url else None,
                reviewer_identity=(remote_reviewer.get("conversation_identity") or
                    BridgeTranscript(service.store).identity_status(remote_reviewer["reviewer_chat_id"]))
                    if remote_reviewer.get("reviewer_chat_id") else None,
                reviewer_session_id=local_reviewer_id or (remote_reviewer.get("reviewer_chat_id") if remote_created or remote_observed else None),
                reviewer_chat_url=remote_reviewer.get("reviewer_url") if remote_created or remote_observed else None,
                reviewer_session=remote_reviewer or None, provider=provider,
                provider_capabilities=provider_capabilities(provider),
                objective_id=plan.task_id, plan_version=plan.version,
                profile_snapshot=state.get("supervision_profile"),
                handoff_mode=state.get("handoff_mode","manual"),
                connection_state="linked" if url else "connection_required",
                lifecycle_state=state.get("state"), revision=state["revision"],
                last_observation_at=activity.get("last_observed_at"),
                last_review_at=external.get("recorded_at"),
                last_delivery_receipt=state.get("last_feedback_receipt"),
                review_exchange=exchange,
                connection_requirements=dict(
                    actual_client_url_required=not bool(url),
                    independent_chat_creation_supported=True,
                    independent_chat_creation_transport="existing_browser_via_mcp",
                    remote_owner_approval_request_supported=True,
                    owner_approval_via_mcp_supported=False,
                    manual_url_required=False if url else None),
                autonomous_handoff_enabled=state.get("handoff_mode","manual")=="autonomous",
                remote_session_created=remote_created, reviewer_session_observed=remote_observed,
                reviewer_selection_modes=["auto","saved","manual"] if provider=="chatgpt" else [],
                worker_link_required=not bool(url), remote_sent=False)
