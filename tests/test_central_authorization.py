from types import SimpleNamespace

from hub.central_authorization import Authority, authorize, policy_capabilities
from hub.owner_policy_adapter import check_native_action
from hub.owner_policy import Snapshot, Tier


def snapshot(tier=Tier.FULL, verified=True):
    return Snapshot(
        policy_revision=7,
        default=tier,
        broker_verified=verified,
        broker_install_identity="fixture" if verified else "",
        broker_key_id="fixture" if verified else "",
    )


def test_full_policy_is_reusable_and_audited(monkeypatch):
    calls = []

    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": snapshot())
    monkeypatch.setattr(
        "hub.owner_broker.authorize_action",
        lambda request: calls.append(request) or {
            "allowed": True,
            "policy_revision": 7,
            "server_identity_verified": True,
        },
    )
    decision = authorize(
        chat_id="a" * 32,
        authority=Authority.AUTOMATION,
        action="simple.connect",
        task_id="b" * 32,
        target="https://chatgpt.com/c/" + "c" * 32,
        arguments={"expected_target_id": "target-1"},
    )
    assert decision.allowed and decision.reusable
    assert decision.authority == "automation"
    assert calls[0]["operation"] == "authority.automation.simple.connect"
    assert calls[0]["policy_revision"] == 7
    assert calls[0]["args"]["authority"] == "automation"


def test_safe_policy_is_read_only_and_never_prompts(monkeypatch):
    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": snapshot(Tier.SAFE, True))
    monkeypatch.setattr(
        "hub.owner_broker.authorize_action",
        lambda request: (_ for _ in ()).throw(AssertionError("broker write not expected")),
    )
    read = authorize(
        chat_id="a" * 32,
        authority=Authority.IDENTITY,
        action="conversation.verify",
    )
    write = authorize(
        chat_id="a" * 32,
        authority=Authority.AUTOMATION,
        action="simple.activate",
    )
    assert read.allowed and read.code == "safe_read"
    assert not write.allowed and write.code == "maintenance_policy_required"


def test_owner_and_protected_actions_cannot_self_expand(monkeypatch):
    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": snapshot())
    monkeypatch.setattr(
        "hub.owner_broker.authorize_action",
        lambda request: (_ for _ in ()).throw(AssertionError("control plane must not reach broker data pipe")),
    )
    owner = authorize(
        chat_id="a" * 32,
        authority=Authority.OWNER,
        action="policy.set",
    )
    unknown = authorize(
        chat_id="a" * 32,
        authority=Authority.AUTOMATION,
        action="arbitrary",
    )
    assert not owner.allowed and owner.owner_control_required
    assert not unknown.allowed and unknown.code == "unknown_action"



def test_maintenance_install_is_reusable_under_full_policy(monkeypatch):
    calls = []
    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": snapshot())
    monkeypatch.setattr(
        "hub.owner_broker.authorize_action",
        lambda request: calls.append(request) or {
            "allowed": True,
            "policy_revision": 7,
            "server_identity_verified": True,
        },
    )
    decision = authorize(
        chat_id="a" * 32,
        authority=Authority.DEVELOPMENT,
        action="maintenance.install",
        task_id="b" * 32,
        action_id="c" * 32,
        target="release-1",
    )
    assert decision.allowed and decision.reusable
    assert calls[0]["operation"] == "authority.development.maintenance.install"


def test_release_operations_route_through_development_policy(monkeypatch):
    calls = []
    monkeypatch.setattr(
        "hub.central_authorization.authorize",
        lambda **kwargs: calls.append(kwargs) or SimpleNamespace(
            allowed=True,
            code="allowed",
            policy_revision=7,
            tier="full",
        ),
    )
    spec = {"function": {"parameters": {"type": "object"}}}
    task = {
        "id": "b" * 32,
        "revision": 3,
        "chat_id": "a" * 32,
        "mode": "code",
    }
    result = check_native_action(
        task,
        "candidate_stage_release",
        {"candidate_id": "candidate-1"},
        spec,
        action_id="c" * 32,
        context_store=None,
        allowed_tools={"candidate_stage_release"},
    )
    assert result is None
    assert calls[0]["authority"] is Authority.DEVELOPMENT
    assert calls[0]["action"] == "maintenance.integrate"
    assert calls[0]["action_id"] == "c" * 32

def test_status_projects_domains_without_mutation(monkeypatch):
    monkeypatch.setattr("hub.owner_broker.owner_snapshot",
                        lambda chat_id="": snapshot())
    status = policy_capabilities("a" * 32)
    assert status["effective"] == "full"
    assert "simple.connect" in status["domains"]["automation"]["allowed_actions"]
    assert "maintenance.modify" in status["domains"]["development"]["allowed_actions"]
    assert status["domains"]["owner"]["allowed_actions"] == []
    assert status["separation"]["identity_is_authorization"] is False
    assert status["separation"]["policy_writes_via_mcp"] is False
