"""Central owner-authorized capability policy.

OwnerBroker remains the only policy authority.  This module maps product
capabilities to explicit authority domains and asks the protected broker for
an exact, auditable decision.  It never treats a caller boolean, OAuth grant,
or conversation URL as owner identity.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import hashlib
import json
import re
from typing import Any


class Authority(str, Enum):
    OWNER = "owner"
    DEVELOPMENT = "development"
    RUNTIME = "runtime"
    AUTOMATION = "automation"
    IDENTITY = "identity"


# The registry is deliberately closed.  New effectful capabilities require a
# reviewed mapping instead of inheriting authority from a broad string prefix.
ACTIONS: dict[Authority, frozenset[str]] = {
    Authority.OWNER: frozenset({"policy.set", "policy.revoke", "broker.install"}),
    Authority.DEVELOPMENT: frozenset({
        "maintenance.modify", "maintenance.build", "maintenance.test",
        "maintenance.integrate", "maintenance.install",
    }),
    Authority.RUNTIME: frozenset({
        "inspect", "execute.reversible", "execute.destructive", "stop",
    }),
    Authority.AUTOMATION: frozenset({
        "simple.connect", "simple.activate", "status.request",
        "continuation.request", "monitor", "stop",
    }),
    Authority.IDENTITY: frozenset({"conversation.verify", "conversation.bind"}),
}

READ_ONLY = frozenset({
    (Authority.RUNTIME, "inspect"),
    (Authority.AUTOMATION, "monitor"),
    (Authority.IDENTITY, "conversation.verify"),
})
PROTECTED = frozenset({
    (Authority.OWNER, "policy.set"),
    (Authority.OWNER, "policy.revoke"),
    (Authority.OWNER, "broker.install"),
    (Authority.DEVELOPMENT, "maintenance.install"),
})


@dataclass(frozen=True)
class AuthorizationDecision:
    allowed: bool
    code: str
    authority: str
    action: str
    policy_revision: int
    effective: str
    source: str
    reusable: bool
    broker_verified: bool
    owner_control_required: bool = False
    request_id: str | None = None

    def public(self) -> dict[str, Any]:
        return asdict(self)


def _stable(value: Any) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, ensure_ascii=True,
        separators=(",", ":")).encode()).hexdigest()


def _valid_id(value: str) -> str:
    if isinstance(value, str) and re.fullmatch(r"[a-f0-9]{32}", value):
        return value
    return hashlib.sha256(str(value).encode()).hexdigest()[:32]


def authorize(
    *,
    chat_id: str,
    authority: Authority | str,
    action: str,
    task_id: str = "",
    task_revision: int = 0,
    action_id: str = "",
    target: str = "",
    arguments: dict[str, Any] | None = None,
    risk: str = "REVERSIBLE_ACTION",
    scope: str = "",
    elevation_requested: bool = False,
) -> AuthorizationDecision:
    """Return the protected broker's exact decision for one capability.

    FULL is reusable because the owner configured it in advance. ASK remains
    one-use and exact. SAFE permits only the closed read-only set. Owner
    control-plane changes and elevation are never made available here.
    """
    from .owner_broker import authorize_action, owner_snapshot
    from .owner_policy import public_status

    try:
        domain = authority if isinstance(authority, Authority) else Authority(authority)
    except ValueError:
        return AuthorizationDecision(False, "unknown_authority", str(authority), action,
                                     0, "safe", "fallback", False, False)
    snapshot = owner_snapshot(chat_id)
    status = public_status(snapshot, chat_id)
    revision = int(status.get("revision") or 0)
    effective = str(status.get("effective") or "safe")
    source = str(status.get("source") or "fallback")
    verified = bool(status.get("owner_broker_verified"))
    if action not in ACTIONS[domain]:
        return AuthorizationDecision(False, "unknown_action", domain.value, action,
                                     revision, effective, source, False, verified)
    if domain is Authority.OWNER or (domain, action) in PROTECTED or elevation_requested:
        return AuthorizationDecision(False, "owner_control_required", domain.value, action,
                                     revision, effective, source, False, verified,
                                     owner_control_required=True)
    if (domain, action) in READ_ONLY and effective == "safe":
        return AuthorizationDecision(True, "safe_read", domain.value, action,
                                     revision, effective, source, True, verified)
    if not verified or effective == "safe":
        return AuthorizationDecision(False, "maintenance_policy_required", domain.value, action,
                                     revision, effective, source, False, verified)

    args = dict(arguments or {})
    args.update({"authority": domain.value, "authority_action": action})
    exact_action = action_id or _stable({
        "chat_id": chat_id, "task_id": task_id, "action": action,
        "target": target, "arguments": args,
    })
    request = {
        "command": "authorize",
        "chat_id": chat_id,
        "task_id": _valid_id(task_id or chat_id),
        "action_id": exact_action,
        "operation": "authority." + domain.value + "." + action,
        "policy_revision": revision,
        "task_revision": int(task_revision),
        "args": args,
        "arguments_hash": _stable(args),
        "target": str(target or "default"),
        "version_hash": _stable({"authority": domain.value, "action": action, "version": 1}),
        "schema_hash": _stable({"authority": domain.value, "action": action, "fields": sorted(args)}),
        "scope": scope or domain.value,
        "risk": risk,
        "elevation_requested": False,
    }
    answer = authorize_action(request)
    allowed = bool(answer.get("allowed") is True
                   and answer.get("policy_revision") == revision)
    code = "authorized" if allowed else str(
        answer.get("reason") or answer.get("error") or "owner_authorization_required")
    return AuthorizationDecision(
        allowed, code, domain.value, action, revision, effective, source,
        allowed and effective == "full", verified,
        request_id=answer.get("request_id"),
    )


def policy_capabilities(chat_id: str = "") -> dict[str, Any]:
    """Read-only projection; it grants and revokes nothing."""
    from .owner_broker import owner_snapshot
    from .owner_policy import public_status

    status = public_status(owner_snapshot(chat_id), chat_id)
    effective = str(status.get("effective") or "safe")
    verified = bool(status.get("owner_broker_verified"))
    domains: dict[str, dict[str, Any]] = {}
    for domain, actions in ACTIONS.items():
        allowed: list[str] = []
        for action in sorted(actions):
            pair = (domain, action)
            if pair in READ_ONLY or (verified and effective == "full" and pair not in PROTECTED
                                     and domain is not Authority.OWNER):
                allowed.append(action)
        domains[domain.value] = {
            "allowed_actions": allowed,
            "owner_managed": domain is Authority.OWNER,
        }
    return {
        "policy_revision": int(status.get("revision") or 0),
        "effective": effective,
        "source": status.get("source"),
        "broker_verified": verified,
        "domains": domains,
        "separation": {
            "identity_is_authorization": False,
            "caller_confirmation_is_owner_identity": False,
            "policy_writes_via_mcp": False,
        },
    }
