"""Read-only session projection from the existing supervisor and chat stores.

This is a view, not a second source of truth or a remote-session creator.
"""
from __future__ import annotations

import hashlib

from ..bridge_transcript import BridgeTranscript


def provider_capabilities(provider: str) -> dict:
    if provider == "chatgpt":
        return dict(can_create_session=False, can_attach_existing_session=False,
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
    return dict(supervisor_id=supervisor_id, worker_chat_id=chat_id,
                worker_chat_url=url, reviewer_session_id=local_reviewer_id,
                reviewer_chat_url=None, provider=provider,
                provider_capabilities=provider_capabilities(provider),
                objective_id=plan.task_id, plan_version=plan.version,
                profile_snapshot=state.get("supervision_profile"),
                connection_state="linked" if url else "connection_required",
                lifecycle_state=state.get("state"), revision=state["revision"],
                last_observation_at=activity.get("last_observed_at"),
                last_review_at=external.get("recorded_at"),
                last_delivery_receipt=state.get("last_feedback_receipt"),
                remote_session_created=False, remote_sent=False)
