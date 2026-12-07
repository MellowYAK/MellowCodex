"""The installed product scope admits future files without expanding outside Hub/tests."""
from types import SimpleNamespace

import pytest

from guard_runtime.mellow_guard.path_policy import source_path_allowed, allowed_test_target
from guard_runtime.mellow_guard.workspace import ExactRepairWorkspace


def test_product_scope_stages_new_source_without_touching_live(tmp_path):
    live = tmp_path / "live"
    (live / "hub").mkdir(parents=True)
    key = tmp_path / "auth.key"
    key.write_text("synthetic-fixture-only", encoding="utf-8")
    config = SimpleNamespace(hub_source=live, staging_root=tmp_path / "staging", auth_file=key)
    workspace = ExactRepairWorkspace(config, allowed_paths=("hub/**", "tests/**"))
    path = "hub/agent_runtime_v2/future_module.py"
    result = workspace.stage_exact_patch({
        "request_id": "product-scope-new-module", "expected_revision": 0,
        "changes": [{"path": path, "original_sha256": None, "content": "VALUE = 1\n"}],
    }, credential="synthetic-fixture-only")
    assert result["state"] == "STAGED"
    assert not (live / path).exists()
    assert source_path_allowed(path, ("hub/**", "tests/**"))
    assert allowed_test_target("test_supervisor_stage5_monitoring.py", ("test_*.py",))


@pytest.mark.parametrize("path", [
    "../outside.py", "hub/../outside.py", "hub/guardian/secret.py",
    "hub/guard_runtime/core.py", "scripts/install.ps1", "tests\\test_escape.py",
    "tests/test_module.py/../secret.py", "hub/new_file.exe",
])
def test_product_scope_rejects_escape_and_protected_paths(path):
    assert not source_path_allowed(path, ("hub/**", "tests/**"))


def test_product_scope_rejects_arbitrary_test_target():
    assert not allowed_test_target("../../test_secret.py", ("test_*.py",))
    assert not allowed_test_target("setup.py", ("test_*.py",))
