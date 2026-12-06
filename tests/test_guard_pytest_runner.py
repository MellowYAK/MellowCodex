"""Guard pytest runner regression: actual child processes, synthetic candidate only."""
import json
import sys
from types import SimpleNamespace

import pytest
from guard_runtime.mellow_guard.test_runner import StagedPatchTester
from guard_runtime.mellow_guard.workspace import digest


@pytest.fixture
def staged(tmp_path):
    key = tmp_path / "fixture-auth"
    key.write_text("synthetic-fixture-only", encoding="utf-8")
    candidate_id = "a" * 32
    candidate = tmp_path / "exact-repairs" / "candidates" / candidate_id
    source = candidate / "source"
    tests = source / "tests"
    tests.mkdir(parents=True)
    (source / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\npythonpath = ["."]\n', encoding="utf-8"
    )
    module = source / "fixture_module.py"
    module.write_text("VALUE = 7\n", encoding="utf-8")
    (tests / "test_fixture.py").write_text(
        "import pytest\nfrom fixture_module import VALUE\n"
        "@pytest.mark.parametrize('n', [1, 2])\n"
        "def test_value(n):\n    assert VALUE == 7 and n > 0\n", encoding="utf-8"
    )
    manifest = {"candidate_id": candidate_id, "revision": 1,
                "changed_files": [{"path": "fixture_module.py",
                                   "original_sha256": None, "sha256": digest(module.read_bytes())}]}
    (candidate / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    tester = StagedPatchTester(SimpleNamespace(staging_root=tmp_path, auth_file=key),
                               allowed_test_targets=["test_fixture.py"], python=sys.executable)
    request = {"request_id": "fixture-pass", "candidate_id": candidate_id,
               "candidate_revision": 1, "target": "test_fixture.py", "timeout_seconds": 20}
    return tester, request, source


def run(staged, **overrides):
    tester, request, _ = staged
    return tester.test_staged_patch({**request, **overrides}, credential="synthetic-fixture-only")


def test_pytest_receipt(staged):
    result = run(staged)
    assert result["verified"] is True
    assert result["tests_executed"] == 2
    assert result["runner"] == "python -I -B -m pytest"
    assert result["source_changed"] is False
    assert run(staged) == result


@pytest.mark.parametrize("body", [
    "def test_failure():\n    assert False\n",
    "import pytest\n@pytest.mark.skip(reason='fixture')\ndef test_skip(): pass\n",
    "pass\n",
])
def test_no_false_green(staged, body):
    _, _, source = staged
    (source / "tests" / "test_fixture.py").write_text(body, encoding="utf-8")
    result = run(staged)
    assert result["verified"] is False
    assert result["tests_executed"] == 0


def test_target_and_hash_protection(staged):
    with pytest.raises(ValueError, match="not installed/authorized"):
        run(staged, target="test_other.py")
    _, _, source = staged
    (source / "fixture_module.py").write_text("VALUE = 8\n", encoding="utf-8")
    with pytest.raises(ValueError, match="hash mismatch"):
        run(staged)
