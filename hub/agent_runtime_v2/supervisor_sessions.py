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


def paired_identity(service, chat_id, state=None):
    """Current reciprocal identity exchange, not remote observation or consent.

    Derive from existing records on every call, so a later MCP URL binding
    updates the pair without recreating the reviewer or a second registry.
    """
    from ..bridge_transcript import conversation_identity
    state=service.read(chat_id) if state is None else state
    transcript=BridgeTranscript(service.store)
    worker=transcript.identity_status(chat_id)
    record=state.get("reviewer_session") or {}
    reviewer=None
    if (record.get("objective_id")==state.get("task_id")
            and record.get("plan_version")==state.get("plan_version")
            and record.get("reviewer_chat_id")
            and record["reviewer_chat_id"]!=chat_id):
        reviewer=transcript.identity_status(record["reviewer_chat_id"])
        if reviewer["conversation_url"]!=record.get("reviewer_url"):
            reviewer=None
    distinct=bool(worker["verified"] and reviewer and reviewer["verified"]
                  and worker["conversation_id"]!=reviewer["conversation_id"])
    ready=bool(distinct and record.get("phase")=="ready"
               and record.get("last_user_id") and record.get("last_reply_id")
               and worker["report_status"]!="conflict"
               and reviewer["report_status"]!="conflict")
    simple=state.get("supervision_mode")=="simple"
    status=("paired" if ready else "identity_conflict" if
            worker["report_status"]=="conflict" or (reviewer and reviewer["report_status"]=="conflict")
            else "worker_url_required" if not worker["verified"] else "worker_linked" if simple else "reviewer_observation_required")
    return dict(worker=worker,reviewer=reviewer,status=status,
                worker_mcp_session_correlated=bool(worker.get("mcp_session_correlated")),
                objective_id=state.get("task_id"),plan_version=state.get("plan_version"),
                paired=ready,authorization_granted=False,
                next_action=(None if ready or status=="worker_linked" else
                    ("MCP correspondence is correlated; the real private URL is unavailable and is required only for browser feedback."
                     if simple and worker.get("mcp_session_correlated") else
                     "Supply the actual worker conversation URL through the existing MCP conversation connection; use a client-observed or user-provided URL, never the local ID or model guess.")
                    if status=="worker_url_required" else
                    "Inspect the existing identity and reviewer observation; do not create another reviewer."))


def mcp_workflow_status(state):
    """Project actual persisted state; never claim a live chat or owner grant."""
    intent=state.get("reviewer_intent") or {}
    if (intent.get("objective_id")!=state.get("task_id") or
            intent.get("plan_version")!=state.get("plan_version")):
        intent={}
    pending=state.get("external_review_pending") or {}
    grant=pending.get("mcp_handoff") or {}
    submission=pending.get("mcp_submission") or {}
    review=state.get("semantic_review") or {}
    result={"auto_reviewer_requested":bool(intent),
        "operation_id":intent.get("operation_id"),
        "authenticated_worker_context":False,"authenticated_reviewer_context":False,
        "provider_start_turn_supported":False,"sharing_authorized":False,
        "continuation_authorized":False,"remote_sent":False,
        "reviewer_delivery":grant.get("delivery") or submission.get("reviewer_delivery") or review.get("reviewer_delivery"),
        "return_delivery":submission.get("return_delivery") or review.get("return_delivery")}
    if intent:
        result.update(state="capability_missing",missing=["authenticated_worker_context","authenticated_reviewer_context","addressed_provider_turn"],
                      protected_operation_state="protected_authorization_unavailable")
        if not state.get("enabled"):result["state"]="inactive"
    else:result["state"]="manual_exchange"
    return result


def session_status(service, chat_id: str) -> dict:
    state = service.read(chat_id)
    if not state.get("revision"):
        return dict(worker_chat_id=chat_id, connection_state="not_configured",
                    lifecycle_state="not_configured", revision=0)
    from . import supervisor_simple as simple
    if simple.is_simple(state):
        transcript=BridgeTranscript(service.store)
        connection=transcript.connection(chat_id)
        identity=transcript.identity_status(chat_id)
        received=state.get("simple_received_worker_url") or identity["conversation_url"] or identity["candidate_url"]
        received_verified=bool(received and received==identity["conversation_url"] and
                               identity["verified"] and identity["report_status"]!="conflict")
        return dict(worker_identity=identity,identity_exchange=paired_identity(service,chat_id,state),
            worker_mcp_session_correlated=bool(identity.get("mcp_session_correlated")),
            worker_received_url=received,worker_url_received=bool(received),
            worker_received_url_verified=received_verified,
            worker_received_url_source=("saved_mcp_locator" if received_verified else
                "mcp_provision" if state.get("simple_received_worker_url") else "identity_report" if received else None),
            worker_identity_prompt=IDENTITY_PROMPT if not identity["verified"] and not received else None,
            identity_report_context=transcript.identity_report_context(chat_id),
            identity_resolution=("identity_conflict" if identity["report_status"]=="conflict" or
                (received and identity["conversation_url"] and received!=identity["conversation_url"]) else
                "saved_locator" if identity["verified"] else
                "candidate_requires_owner_confirmation" if identity["candidate_url"] else
                "client_identity_unavailable" if identity["report"] is not None else "identity_report_required"),
            worker_transport=connection["transport"],automatic_status_requests=bool(service.status_request_grant(state)),automatic_continuation=bool((service.status_request_grant(state) or {}).get("continue_remaining")),
            supervision_mode="simple",worker_chat_id=chat_id,worker_chat_url=connection.get("url"),
            supervisor_id=hashlib.sha256((chat_id+":"+state["task_id"]).encode()).hexdigest()[:32],
            objective_id=state["task_id"],plan_version=state["plan_version"],revision=state["revision"],
            lifecycle_state=state["state"],provider="local",reviewer_session_id=None,
            connection_state="linked" if connection.get("url") else "connection_required",
            simple=simple.projection(service,state),mission_contract=simple.contract(state),remote_sent=False,last_delivery_verified=bool(service.status_request_receipt(state)),
            next_action=(("Confirm the reported exact candidate in the local owner UI." if identity["candidate_url"] else
                ("MCP correspondence is correlated without a URL; a verified private URL is still required for browser feedback."
                 if identity.get("mcp_session_correlated") else
                 "Use identity_report_context to submit actual observed identity; if unavailable, an authorized client identity source is required."))
                if not identity["verified"] else
                "In the local owner UI, enable automatic status requests or bounded continuation and connect the exact worker browser."
                if not service.status_request_grant(state) else
                "Monitor the existing browser connection and current delivery receipt."))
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
    mcp_pair=None
    if grant.get("reviewer_chat_id") and not grant.get("remote_owner_binding"):
        mcp_pair={k:grant[k] for k in ("worker_chat_id","reviewer_chat_id","project_id","transport",
                   "local_identities_validated","remote_identity_verified")}
    elif external.get("local_mcp_pair"):
        mcp_pair=external["local_mcp_pair"]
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
                      recipient=mcp_pair,owner_confirmation_required=True,advisory_only=True,
                      remote_sent=False,continuation_authorized=False)
    return dict(supervisor_id=supervisor_id, worker_chat_id=chat_id,
                worker_chat_url=url,
                identity_exchange=paired_identity(service,chat_id,state),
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
                mcp_identity_exchange=mcp_pair,
                mcp_workflow=mcp_workflow_status(state),
                connection_requirements=dict(
                    mcp_advisory_requires_url=False,
                    mcp_advisory_requires_owner_invitation=True,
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
