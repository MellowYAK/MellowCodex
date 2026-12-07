"""Pinned, bounded test execution against a Guard-owned staged candidate."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import uuid
from .path_policy import PRODUCT_TEST_SCOPE, allowed_test_target

try:
    from .workspace import authenticate, atomic_json, canonical, digest, exact_path
except ImportError:
    from workspace import authenticate, atomic_json, canonical, digest, exact_path

_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,95}$")
_PATTERN = re.compile(r"^test_[A-Za-z0-9_]{1,80}\.py$")


def file_hashes(root: Path) -> dict:
    result = {}
    for base, dirs, files in os.walk(root, followlinks=False):
        for directory in dirs:
            if (Path(base) / directory).is_symlink():
                raise ValueError("Linked test directory")
        for name in files:
            path = Path(base) / name
            if path.is_symlink() or not path.is_file():
                raise ValueError("Linked test file")
            rel = path.relative_to(root).as_posix()
            result[rel] = digest(path.read_bytes())
    return dict(sorted(result.items()))


class StagedPatchTester:
    def __init__(self, config, *, allowed_test_targets, python):
        self.config = config
        self.targets = frozenset(allowed_test_targets)
        if not self.targets or any(x != PRODUCT_TEST_SCOPE and not _PATTERN.fullmatch(x) for x in self.targets):
            raise ValueError("Installed pinned test targets required")
        if python is None or not Path(python).is_absolute() or Path(python).is_symlink():
            raise ValueError("Explicit trusted Guard runner Python path required")
        self.python = Path(python).resolve()
        if not self.python.is_file():
            raise ValueError("Installed trusted Guard runner Python not found")
        self.root = Path(config.staging_root).resolve() / "exact-repairs"

    def test_staged_patch(self, request: dict, *, credential: str) -> dict:
        authenticate(Path(self.config.auth_file), credential)
        if not isinstance(request, dict):
            raise ValueError("Test request object required")
        if set(request) != {"request_id", "candidate_id", "candidate_revision", "target", "timeout_seconds"}:
            raise ValueError("Exact test request contract required")
        request_id, candidate_id = request["request_id"], request["candidate_id"]
        revision, target, timeout = request["candidate_revision"], request["target"], request["timeout_seconds"]
        if any(not isinstance(v, str) or not _ID.fullmatch(v) for v in (request_id, candidate_id)):
            raise ValueError("Invalid test/candidate ID")
        if type(revision) is not int or revision < 1:
            raise ValueError("Invalid candidate revision")
        if not allowed_test_target(target, self.targets):
            raise ValueError("Test target not installed/authorized")
        if type(timeout) is not int or not 1 <= timeout <= 60:
            raise ValueError("Test deadline must be within 1..60 seconds")
        candidate = self.root / "candidates" / candidate_id
        if candidate.is_symlink() or not candidate.is_dir():
            raise ValueError("Unknown candidate")
        manifest_path = candidate / "manifest.json"
        manifest_data = manifest_path.read_bytes()
        manifest = json.loads(manifest_data)
        if manifest["candidate_id"] != candidate_id or manifest["revision"] != revision:
            raise ValueError("Candidate/revision binding mismatch")
        source = candidate / "source"
        if source.is_symlink() or not source.is_dir():
            raise ValueError("Invalid staged source")
        if not exact_path(source, "tests/" + target).is_file():
            raise ValueError("Pinned test file absent from staged source")
        for item in manifest["changed_files"]:
            file = exact_path(source, item["path"])
            if not file.is_file() or digest(file.read_bytes()) != item["sha256"]:
                raise ValueError("Candidate patch hash mismatch")
        fingerprint = digest(canonical(request))
        receipts = candidate
        receipt_path = receipts / ("receipt-" + request_id + ".json")
        if receipt_path.exists():
            old = json.loads(receipt_path.read_text())
            if old["request_sha256"] != fingerprint:
                raise ValueError("Test idempotency key conflict")
            return dict(old, receipt_path=str(receipt_path.resolve()), receipt_sha256=digest(receipt_path.read_bytes()))
        exclusive = receipts / ("receipt-" + request_id + ".lock")
        with exclusive.open("x") as lock:
            lock.write(fingerprint)
        try:
            before = file_hashes(source)
            env = dict(os.environ)
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            env["PYTHONNOUSERSITE"] = "1"
            # Project tests use pytest; retain the installed interpreter, exact
            # allowlisted target, deadline and before/after byte verification.
            env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
            env.pop("PYTEST_ADDOPTS", None)
            env.pop("PYTEST_PLUGINS", None)
            command = [str(self.python), "-I", "-B", "-m", "pytest", "-q",
                       "-p", "no:cacheprovider", "--color=no", "-o", "addopts=",
                       "tests/" + target]
            timed_out = False
            try:
                completed = subprocess.run(
                    command, cwd=str(source), env=env, stdin=subprocess.DEVNULL,
                    capture_output=True, timeout=timeout, check=False)
                exit_code = completed.returncode
                output = (completed.stdout + completed.stderr)[-8192:].decode("utf-8", "replace")
            except subprocess.TimeoutExpired as exc:
                timed_out = True
                exit_code = None
                output = ((exc.stdout or b"") + (exc.stderr or b""))[-8192:].decode("utf-8", "replace")
            after = file_hashes(source)
            source_changed = before != after
            match = re.search(r"(?m)^=*\s*([1-9][0-9]*) passed(?:, [^\r\n]+)?\s+in [0-9.]+s\s*=*\s*$", output)
            tests_executed = int(match.group(1)) if match else 0
            receipt = {"request_id": request_id, "request_sha256": fingerprint,
                       "candidate_id": candidate_id, "candidate_revision": revision,
                       "revision": revision,
                       "manifest_sha256": digest(manifest_data),
                       "changed_files": manifest["changed_files"],
                       "source_hashes_before": before, "source_hashes_after": after,
                       "target": target, "tests_executed": tests_executed, "runner": "python -I -B -m pytest",
                       "exit_code": exit_code, "timeout": timed_out,
                       "timed_out": timed_out,
                       "timeout_seconds": timeout, "source_changed": source_changed,
                       "output_tail": output,
                       "verified": exit_code == 0 and tests_executed > 0 and not timed_out and not source_changed}
            atomic_json(receipt_path, receipt)
            return dict(receipt, receipt_path=str(receipt_path.resolve()), receipt_sha256=digest(receipt_path.read_bytes()))
        finally:
            exclusive.unlink(missing_ok=True)


def test_staged_patch(request: dict, *, credential: str, config, allowed_test_targets, python) -> dict:
    return StagedPatchTester(config, allowed_test_targets=allowed_test_targets, python=python).test_staged_patch(request, credential=credential)
