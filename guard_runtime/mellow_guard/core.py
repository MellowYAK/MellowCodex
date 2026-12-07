"""Standalone, credential-gated Guard control plane, independent of Hub imports."""
from __future__ import annotations
import ast
import hashlib
import hmac
import json
from pathlib import Path
import re
import uuid

from .config import GuardConfig
from .journal import GuardJournal, sha, safe, read_json, write_json_atomic
from .supervisor import OwnedServices


class GuardError(RuntimeError):
    pass


class GuardConflict(GuardError):
    pass


def _request_id(value):
    if not isinstance(value, str) or not 8 <= len(value) <= 100 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9:_-]*", value):
        raise ValueError("Stable bounded request_id required")
    return value


def _digest(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{64}", value):
        raise ValueError("Lowercase SHA-256 digest required")
    return value


def _scope(relative):
    if (not isinstance(relative, str) or not relative or
        not relative.endswith((".py", ".txt", ".md", ".json", ".toml", ".js", ".css", ".html")) or
        not relative.startswith(("hub/", "tests/")) or
        relative.startswith(("hub/guardian/", "hub/guard_runtime/", "tests/../")) or
        any(part in ("", ".", "..") for part in relative.split("/")) or
        ":" in relative or "\\\\" in relative):
        raise ValueError("Only authorized Hub/test source paths; never Guard runtime")
    return relative


class GuardCore:
    """Use only fixed installed config. All methods are gated by local secret.

    D's MCP server handles transport security; passing a validated credential
    does not grant additional paths, executable choices, ports or shell access.
    """
    def __init__(self, config: GuardConfig, services=None):
        self.config = config
        self.journal = GuardJournal(config.home)
        self.services = services if services is not None else OwnedServices(config)

    def inspect_source(self, request: dict, *, credential):
        """Authenticated read-only source inspection using installed allowlist.

        Neither a caller-selected config nor a caller-selected allowlist is
        accepted.  The E workspace implementation bounds reads and streams
        the file SHA-256, including sources larger than one MiB.
        """
        self._authorize(credential)
        if not self.config.allowed_paths:
            raise GuardConflict("Installed Guard repair allowlist is empty")
        from .workspace import inspect_source
        return inspect_source(request, credential=credential,
                              config=self.config,
                              allowed_paths=self.config.allowed_paths)

    def stage_exact_patch(self, request: dict, *, credential):
        """Delegate exact staging to E; installed writable paths cannot be requested by client."""
        self._authorize(credential)
        if not self.config.allowed_paths:
            raise GuardConflict("Installed Guard repair allowlist is empty")
        from .workspace import stage_exact_patch
        return stage_exact_patch(request, credential=credential,
                                 config=self.config,
                                 allowed_paths=self.config.allowed_paths)

    def test_staged_patch(self, request: dict, *, credential):
        """Delegate actual pinned tests to E with independent trusted interpreter."""
        self._authorize(credential)
        if not self.config.allowed_test_targets or self.config.test_python is None:
            raise GuardConflict("Installed independent test policy is incomplete")
        from .test_runner import test_staged_patch
        return test_staged_patch(request, credential=credential,
                                 config=self.config,
                                 allowed_test_targets=self.config.allowed_test_targets,
                                 python=self.config.test_python)

    def _authorize(self, credential):
        expected = self.config.auth_file.read_bytes().strip()
        supplied = (credential.encode("utf-8") if isinstance(credential, str)
                    else credential if isinstance(credential, bytes) else b"")
        if len(expected) < 32 or not hmac.compare_digest(supplied, expected):
            raise PermissionError("Guard credential invalid")

    def _bound_source(self, path):
        if not isinstance(path, str):
            raise ValueError("Staged source path required")
        original = Path(path)
        if not original.is_absolute() or original.is_symlink() or not original.is_dir():
            raise ValueError("Untrusted release source")
        root = self.config.staging_root.resolve()
        resolved = original.resolve()
        if not resolved.is_relative_to(root) or resolved == root:
            raise ValueError("Release source outside installed staging root")
        return resolved

    def _evidence(self, spec, files, source):
        if not isinstance(spec, dict):
            raise ValueError("Signed-in director evidence required")
        receipt_path = spec.get("receipt_path")
        receipt_digest = _digest(spec.get("receipt_sha256"))
        if not isinstance(receipt_path, str):
            raise ValueError("Receipt path required")
        receipt_file = Path(receipt_path)
        if (not receipt_file.is_absolute() or receipt_file.is_symlink() or
            not receipt_file.resolve().is_relative_to(self.config.staging_root.resolve())):
            raise ValueError("Receipt must be inside owned candidate staging")
        raw = receipt_file.read_bytes()
        if sha(raw) != receipt_digest:
            raise GuardConflict("Candidate test receipt digest changed")
        receipt = json.loads(raw)
        if (receipt.get("verified") is not True or receipt.get("source_changed")
            or receipt.get("timed_out") or receipt.get("exit_code") != 0):
            raise GuardConflict("Exact verified candidate receipt required")
        revision = spec.get("candidate_revision")
        candidate_id = spec.get("candidate_id")
        if (type(revision) is not int or revision < 0 or
            not isinstance(candidate_id, str) or not re.fullmatch(r"[a-f0-9]{32}", candidate_id)):
            raise ValueError("Candidate identity and revision required")
        if (receipt.get("revision", receipt.get("tested_revision")) != revision or
            receipt.get("candidate_id", candidate_id) != candidate_id):
            raise GuardConflict("Candidate receipt identity mismatch")
        if "approval" in spec:
            raise ValueError("Semantic approval must use authenticated GuardCore.approve")
        candidate = source.parent
        if (source.name != "source"
            or candidate.parent.name != "candidates"
            or candidate.name != candidate_id
            or receipt_file.resolve().parent != candidate
            or not receipt_file.name.startswith("receipt-")
            or receipt_file.suffix != ".json"):
            raise GuardConflict("Receipt and source must belong to one exact staged candidate")
        manifest_file = candidate / "manifest.json"
        if manifest_file.is_symlink() or not manifest_file.is_file():
            raise GuardConflict("Guard-owned staged candidate manifest missing")
        manifest_raw = manifest_file.read_bytes()
        manifest = json.loads(manifest_raw)
        entries = manifest.get("changed_files")
        if (manifest.get("candidate_id") != candidate_id
            or manifest.get("revision") != revision
            or not isinstance(entries, list)
            or len(entries) != len(files)):
            raise GuardConflict("Candidate manifest identity mismatch")
        by_path = {}
        for entry in entries:
            if (not isinstance(entry, dict)
                or set(entry) != {"path", "original_sha256", "sha256"}
                or entry["path"] in by_path):
                raise GuardConflict("Staged manifest has invalid or duplicate changes")
            by_path[entry["path"]] = entry
        if (set(by_path) != set(files)
            or any(by_path[path]["sha256"] != digest for path,digest in files.items())):
            raise GuardConflict("Prepared changes differ from exact staged manifest")
        if (receipt.get("manifest_sha256") != sha(manifest_raw)
            or receipt.get("candidate_revision") != revision
            or receipt.get("changed_files") != entries
            or receipt.get("timeout") is True
            or receipt.get("tests_executed", 0) <= 0):
            raise GuardConflict("Test receipt does not bind complete staged artifact")
        for path in files:
            live = safe(self.config.hub_source, path)
            actual = sha(live.read_bytes()) if live.is_file() else None
            if by_path[path]["original_sha256"] != actual:
                raise GuardConflict("Staged original file hashes changed")
        return {"candidate_id": candidate_id, "candidate_revision": revision,
                "receipt_sha256": receipt_digest,
                "manifest_sha256": sha(manifest_raw),
                "receipt_path": str(receipt_file.resolve())}

    def prepare(self, request: dict, *, credential):
        """Stage reviewed bytes under Guard's own journal, with no live writes."""
        self._authorize(credential)
        if not isinstance(request, dict):
            raise ValueError("Structured prepare request required")
        request_id = _request_id(request.get("request_id"))
        if request.get("service_id") != "hub":
            raise ValueError("Only the installed Hub service may be updated")
        source = self._bound_source(request.get("source_dir"))
        files = request.get("files")
        if (not isinstance(files, dict) or not 1 <= len(files) <= 30):
            raise ValueError("Explicit bounded changed-file manifest required")
        if not self.config.allowed_paths:
            raise GuardConflict("Installed writable repair allowlist required")
        for rel, digest in files.items():
            _scope(rel)
            if rel not in self.config.allowed_paths:
                raise GuardConflict("Changed path not in installed allowlist: "+rel)
            _digest(digest)
        proof = self._evidence(request.get("evidence"), files, source)
        normalized = {"service_id": "hub", "source_dir": str(source),
                      "files": dict(sorted(files.items())), "evidence": proof}
        fingerprint = sha(json.dumps(normalized, sort_keys=True).encode())
        with self.journal.lock():
            existing = self.journal.request_index().get(request_id)
            if existing:
                if existing["fingerprint"] != fingerprint:
                    raise GuardConflict("Prepare request identity reused with altered payload")
                return self._status(existing["update_id"])
            snapshots = {}
            changes = []
            for rel, new_hash in sorted(files.items()):
                new_file = safe(source, rel)
                if not new_file.is_file():
                    raise ValueError("Candidate staged file is missing")
                new_data = new_file.read_bytes()
                if sha(new_data) != new_hash:
                    raise GuardConflict("Candidate staged bytes changed")
                if rel.endswith(".py"):
                    ast.parse(new_data, filename=rel)
                target = safe(self.config.hub_source, rel)
                previous = target.read_bytes() if target.is_file() else None
                if previous is not None and sha(previous) == new_hash:
                    continue
                snapshots[rel] = {"new": new_data}
                if previous is not None:
                    snapshots[rel]["old"] = previous
                changes.append({"path": rel, "old": sha(previous) if previous is not None else None,
                                "new": new_hash})
            if not changes:
                raise GuardConflict("No new bytes to stage")
            update_id = uuid.uuid4().hex
            manifest = {"update_id": update_id, "request_id": request_id,
                        "request_fingerprint": fingerprint, "service_id": "hub",
                        "guard_version": self.config.guard_version,
                        "hub_source": str(self.config.hub_source.resolve()),
                        "changes": changes, "evidence": proof}
            result = self.journal.create(manifest, snapshots)
            self.journal.set_request(request_id, fingerprint, update_id)
            return self._status(update_id)

    def _manifest_sha256(self, update_id):
        return sha((self.journal.location(update_id) / "manifest.json").read_bytes())

    def _approval_payload(self, request):
        if not isinstance(request, dict):
            raise ValueError("Explicit structured semantic review required")
        update_id = request.get("update_id")
        self.journal.location(update_id)
        result = {
            "update_id": update_id,
            "request_id": _request_id(request.get("request_id")),
            "manifest_sha256": _digest(request.get("manifest_sha256")),
            "receipt_sha256": _digest(request.get("receipt_sha256")),
            "candidate_id": request.get("candidate_id"),
            "candidate_revision": request.get("candidate_revision"),
            "changed_paths": request.get("changed_paths"),
            "reason": request.get("reason"),
            "approved": True,
            "provenance": "authenticated_guard_approval_call",
        }
        if (not isinstance(result["candidate_id"], str)
            or not re.fullmatch(r"[a-f0-9]{32}", result["candidate_id"])
            or type(result["candidate_revision"]) is not int
            or result["candidate_revision"] < 0
            or not isinstance(result["changed_paths"], list)
            or not result["changed_paths"]
            or len(result["changed_paths"]) > 30
            or result["changed_paths"] != sorted(set(result["changed_paths"]))
            or any(not isinstance(path, str) for path in result["changed_paths"])
            or not isinstance(result["reason"], str)
            or not 1 <= len(result["reason"].strip()) <= 1000):
            raise ValueError("Exact changed paths, revision and director reason required")
        return result

    def _approval_mac(self, payload):
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        key = self.config.auth_file.read_bytes().strip()
        if len(key) < 32:
            raise PermissionError("Installed Guard credential is invalid")
        return hmac.new(key, raw, hashlib.sha256).hexdigest()

    def _stored_approval(self, update_id, manifest):
        approval_path = self.journal.location(update_id) / "approval.json"
        if approval_path.is_symlink():
            raise GuardConflict("Linked Guard approval file is forbidden")
        if not approval_path.exists():
            return None
        try:
            saved = read_json(approval_path)
            mac = saved.pop("mac")
            if (not isinstance(mac, str)
                or not hmac.compare_digest(mac, self._approval_mac(saved))):
                raise GuardConflict("Guard approval provenance was changed")
            expected = {
                "update_id": update_id,
                "manifest_sha256": self._manifest_sha256(update_id),
                "receipt_sha256": manifest["evidence"]["receipt_sha256"],
                "candidate_id": manifest["evidence"]["candidate_id"],
                "candidate_revision": manifest["evidence"]["candidate_revision"],
                "changed_paths": [item["path"] for item in manifest["changes"]],
            }
            if saved.get("approved") is not True or any(
                saved.get(field) != value for field, value in expected.items()
            ):
                raise GuardConflict("Stored approval differs from exact candidate manifest")
            receipt = Path(manifest["evidence"]["receipt_path"])
            if (not receipt.is_file() or receipt.is_symlink()
                or sha(receipt.read_bytes()) != expected["receipt_sha256"]):
                raise GuardConflict("Verified receipt was changed after approval")
            return saved
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise GuardConflict("Stored Guard approval is invalid") from exc

    def _status(self, update_id, manifest=None):
        manifest = manifest or self._validated_update(update_id)
        state = self.journal.status(update_id)
        approval = self._stored_approval(update_id, manifest)
        return dict(state,
                    manifest_sha256=self._manifest_sha256(update_id),
                    changed_paths=[item["path"] for item in manifest["changes"]],
                    approved=approval is not None,
                    approval_request_id=approval["request_id"] if approval else None)

    def status(self, update_id: str, *, credential):
        self._authorize(credential)
        return self._status(update_id)

    def approve(self, request: dict, *, credential):
        """Authenticated GPT director review, independent of any Hub process.

        This is the ONLY supported writer of Guard's semantic approval record.
        The saved approval MAC binds provenance, changed files, receipt and
        manifest; it is never synthesized during prepare or activation.
        """
        self._authorize(credential)
        review = self._approval_payload(request)
        update_id = review["update_id"]
        with self.journal.lock():
            manifest = self._validated_update(update_id)
            if (review["manifest_sha256"] != self._manifest_sha256(update_id)
                or review["receipt_sha256"] != manifest["evidence"]["receipt_sha256"]
                or review["candidate_id"] != manifest["evidence"]["candidate_id"]
                or review["candidate_revision"] != manifest["evidence"]["candidate_revision"]
                or review["changed_paths"] != [x["path"] for x in manifest["changes"]]):
                raise GuardConflict("Director approval must bind exact reviewed manifest")
            previous = self._stored_approval(update_id, manifest)
            if previous:
                if previous != review:
                    raise GuardConflict("Guard semantic review already recorded differently")
                return self._status(update_id, manifest)
            if self.journal.status(update_id)["state"] != "PREPARED":
                raise GuardConflict("Semantic approval requires PREPARED update")
            payload = dict(review, mac=self._approval_mac(review))
            write_json_atomic(self.journal.location(update_id) / "approval.json", payload)
            return self._status(update_id, manifest)

    def _install(self, update_id, manifest, *, rollback=False):
        """Whole-set preflight first; atomic per-file replacements after stop."""
        changes = manifest["changes"]
        root = self.config.hub_source
        for entry in changes:
            target = safe(root, entry["path"])
            actual = sha(target.read_bytes()) if target.is_file() else None
            allowed = (entry["old"], entry["new"]) if rollback else (entry["old"],)
            if actual not in allowed:
                raise GuardConflict("Live Hub source drift: " + entry["path"])
        folder = self.journal.location(update_id)
        from .journal import write_bytes_atomic
        for entry in changes:
            target = safe(root, entry["path"])
            digest = entry["old"] if rollback else entry["new"]
            if digest is None:
                if target.exists():
                    target.unlink()
            else:
                version = "old" if rollback else "new"
                blob = safe(folder / version, entry["path"]).read_bytes()
                if sha(blob) != digest:
                    raise GuardConflict("Verified Guard backup changed")
                write_bytes_atomic(target, blob)

    def _validated_update(self, update_id):
        manifest = self.journal.verified_manifest(update_id)
        if (manifest["service_id"] != "hub" or
            Path(manifest["hub_source"]).resolve() != self.config.hub_source.resolve() or
            manifest["guard_version"] != self.config.guard_version):
            raise GuardConflict("Update not bound to installed Guard or Hub identity")
        return manifest

    def activate(self, request: dict, *, credential):
        self._authorize(credential)
        if not isinstance(request, dict):
            raise ValueError("Activation request required")
        request_id = _request_id(request.get("request_id"))
        update_id = request.get("update_id")
        with self.journal.lock():
            manifest = self._validated_update(update_id)
            status = self.journal.status(update_id)
            previous = status.get("activation_request_id")
            if previous:
                if previous != request_id:
                    raise GuardConflict("Activation already claimed by another request")
                return status  # Never replay an uncertain activation.
            if status["state"] != "PREPARED":
                raise GuardConflict("Update is not in the PREPARED state")
            if self._stored_approval(update_id, manifest) is None:
                raise GuardConflict("Explicit authenticated GPT approval required")
            # Preflight before taking services down.
            for change in manifest["changes"]:
                target = safe(self.config.hub_source, change["path"])
                current = sha(target.read_bytes()) if target.is_file() else None
                if current != change["old"]:
                    raise GuardConflict("Live Hub source diverged before stop")
            # Persist claim before any service or file effect.
            self.journal.record(update_id, "STOPPING", activation_request_id=request_id)
            try:
                self.services.stop()
                self.journal.record(update_id, "INSTALLING")
                self._install(update_id, manifest)
                self.journal.record(update_id, "STARTING")
                self.services.start()
                if not self.services.healthy():
                    raise RuntimeError("Updated Hub services did not become healthy")
                return self.journal.record(update_id, "ACTIVE_VERIFIED")
            except Exception as error:
                self.journal.record(update_id, "ROLLING_BACK", error=str(error)[:500])
                try:
                    self.services.stop()
                    self._install(update_id, manifest, rollback=True)
                    self.services.start()
                    if not self.services.healthy():
                        raise RuntimeError("Previous Hub services failed health check")
                    return self.journal.record(update_id, "ROLLED_BACK")
                except Exception as rollback_error:
                    return self.journal.record(update_id, "RECOVERY_REQUIRED",
                                               rollback_error=str(rollback_error)[:500])

    def recover(self, request: dict, *, credential):
        """Manual recovery only. Rollback, never silently repeat the installation."""
        self._authorize(credential)
        if not isinstance(request, dict) or request.get("recover") is not True:
            raise ValueError("Explicit recover=true required")
        request_id = _request_id(request.get("request_id"))
        update_id = request.get("update_id")
        with self.journal.lock():
            manifest = self._validated_update(update_id)
            state = self.journal.status(update_id)
            existing = state.get("recovery_request_id")
            if existing:
                if existing == request_id:
                    return state
                if state["state"] != "RECOVERY_REQUIRED":
                    raise GuardConflict("Recovery request identity conflict")
            if state["state"] in ("ACTIVE_VERIFIED", "ROLLED_BACK"):
                return state
            if state["state"] not in ("STOPPING","INSTALLING","STARTING",
                                       "ROLLING_BACK","RECOVERY_REQUIRED"):
                raise GuardConflict("Recovery requires an interrupted update")
            attempts = list(state.get("recovery_attempts", []))
            if existing:
                attempts.append({"request_id": existing, "error": state.get("rollback_error")})
            self.journal.record(update_id, "ROLLING_BACK", recovery_request_id=request_id,
                                recovery_attempts=attempts)
            try:
                self.services.stop()
                self._install(update_id, manifest, rollback=True)
                self.services.start()
                if not self.services.healthy():
                    raise RuntimeError("Previous Hub services failed recovery health check")
                return self.journal.record(update_id, "ROLLED_BACK")
            except Exception as exc:
                return self.journal.record(update_id, "RECOVERY_REQUIRED",
                                           rollback_error=str(exc)[:500])

    def service_status(self, service_id: str, *, credential):
        self._authorize(credential)
        if service_id != "hub":
            raise ValueError("Only the owned Hub service is supported")
        return self.services.service_status()

    def start_owned_service(self, service_id: str, *, credential):
        self._authorize(credential)
        if service_id != "hub":
            raise ValueError("Only the owned Hub service is supported")
        with self.journal.lock():
            self.services.start()
            if not self.services.healthy():
                self.services.stop()
                raise RuntimeError("Owned Hub service failed health checks")
            return self.services.service_status()
