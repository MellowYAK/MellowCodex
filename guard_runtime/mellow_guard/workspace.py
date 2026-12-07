"""Exact-file repair staging independent of the Hub runtime.

This module performs no semantic approval and never modifies live source.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import uuid
from .path_policy import PRODUCT_PATH_SCOPES, source_path_allowed

_HEX = re.compile(r"^[0-9a-f]{64}$")
_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,95}$")
_EXCLUDES = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules", "artifacts"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def exact_path(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ValueError("Invalid relative path")
    part = PurePosixPath(name)
    if part.is_absolute() or any(x in ("", ".", "..") for x in part.parts):
        raise ValueError("Invalid relative path")
    root = root.resolve()
    result = root.joinpath(*part.parts)
    for node in (result, *result.parents):
        if node == root.parent:
            break
        if node.is_symlink() or (hasattr(node, "is_junction") and node.is_junction()):
            raise ValueError("Linked path forbidden")
    if not result.resolve().is_relative_to(root):
        raise ValueError("Path escapes root")
    return result


def authenticate(auth_file: Path, credential: str) -> None:
    if not isinstance(credential, str) or not credential:
        raise PermissionError("Guard authentication required")
    if auth_file.is_symlink():
        raise PermissionError("Linked auth file")
    expected = auth_file.read_text(encoding="utf-8").strip()
    if not hmac.compare_digest(credential.encode(), expected.encode()):
        raise PermissionError("Guard authentication failed")


def atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    with temporary.open("xb") as handle:
        handle.write(canonical(value))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def snapshot(source: Path, target: Path) -> None:
    """Snapshot ordinary files only, refusing symlinks; avoid runtime/cache state."""
    files = 0
    total = 0
    for base, dirs, names in os.walk(source, followlinks=False):
        basepath = Path(base)
        dirs[:] = [d for d in dirs if d not in _EXCLUDES]
        if any((basepath / d).is_symlink() for d in dirs):
            raise ValueError("Linked source directory")
        for name in names:
            source_file = basepath / name
            if source_file.is_symlink() or not source_file.is_file():
                raise ValueError("Linked/nonregular source file")
            rel = source_file.relative_to(source).as_posix()
            data = source_file.read_bytes()
            files += 1
            total += len(data)
            if files > 3000 or total > 32 * 1024 * 1024:
                raise ValueError("Repair snapshot exceeds installed bounds")
            dest = exact_path(target, rel)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)


class ExactRepairWorkspace:
    def __init__(self, config, *, allowed_paths):
        self.config = config
        self.paths = frozenset(allowed_paths)
        if not self.paths:
            raise ValueError("Installed allowlist required")
        for path in self.paths:
            if path not in PRODUCT_PATH_SCOPES:
                exact_path(Path(config.hub_source), path)
        self.staging = Path(config.staging_root).resolve() / "exact-repairs"
        live = Path(config.hub_source).resolve()
        if self.staging.is_relative_to(live) or live.is_relative_to(self.staging):
            raise ValueError("Staging overlaps source")

    def stage_exact_patch(self, request: dict, *, credential: str) -> dict:
        authenticate(Path(self.config.auth_file), credential)
        if not isinstance(request, dict):
            raise ValueError("Request object required")
        request_id = request.get("request_id")
        changes = request.get("changes")
        expected_revision = request.get("expected_revision")
        if not isinstance(request_id, str) or not _ID.fullmatch(request_id):
            raise ValueError("Invalid request ID")
        if type(expected_revision) is not int or expected_revision < 0:
            raise ValueError("Invalid expected revision")
        if not isinstance(changes, list) or not 1 <= len(changes) <= 12:
            raise ValueError("Bounded exact changes required")
        normalized = {}
        for item in changes:
            if not isinstance(item, dict) or set(item) != {"path", "original_sha256", "content"}:
                raise ValueError("Exact change contract required")
            path, original, content = item["path"], item["original_sha256"], item["content"]
            if not source_path_allowed(path, self.paths) or path in normalized:
                raise ValueError("Path not authorized or duplicate")
            if original is not None and (not isinstance(original, str) or not _HEX.fullmatch(original)):
                raise ValueError("Invalid original SHA")
            if not isinstance(content, str) or len(content.encode("utf-8")) > 256 * 1024:
                raise ValueError("Patch content invalid or too large")
            normalized[path] = (original, content.encode("utf-8"))
        fingerprint = digest(canonical(request))
        self.staging.mkdir(parents=True, exist_ok=True)
        index = self.staging / "requests" / (request_id + ".json")
        if index.is_file():
            old = json.loads(index.read_text(encoding="utf-8"))
            if old["request_sha256"] != fingerprint:
                raise ValueError("Idempotency key conflict")
            return old["result"]
        # Atomic admission mutex: concurrent callers must not claim the same revision.
        lock = self.staging / ".stage-lock"
        lock.mkdir()
        try:
            if index.is_file():
                old = json.loads(index.read_text(encoding="utf-8"))
                if old["request_sha256"] != fingerprint:
                    raise ValueError("Idempotency key conflict")
                return old["result"]
            version_file = self.staging / "revision.json"
            revision = json.loads(version_file.read_text())["revision"] if version_file.exists() else 0
            if revision != expected_revision:
                raise ValueError("Stale Guard staging revision")
            source = Path(self.config.hub_source).resolve()
            for path, (original, data) in normalized.items():
                p = exact_path(source, path)
                old = digest(p.read_bytes()) if p.is_file() else None
                if old != original:
                    raise ValueError("Original source SHA mismatch: " + path)
                if not data:
                    raise ValueError("Empty replacement forbidden")
            identifier = uuid.uuid4().hex
            candidate = self.staging / "candidates" / identifier
            candidate.mkdir(parents=True)
            try:
                work = candidate / "source"
                work.mkdir()
                snapshot(source, work)
                manifests = []
                for path, (original, data) in normalized.items():
                    dst = exact_path(work, path)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(data)
                    manifests.append({"path": path, "original_sha256": original, "sha256": digest(data)})
                manifest = {"candidate_id": identifier, "revision": revision + 1,
                            "request_id": request_id, "request_sha256": fingerprint,
                            "changed_files": sorted(manifests, key=lambda x: x["path"])}
                atomic_json(candidate / "manifest.json", manifest)
                result = {"candidate_id": identifier, "candidate_revision": revision + 1,
                          "changed_paths": sorted(normalized), "manifest_sha256": digest(canonical(manifest)),
                          "state": "STAGED"}
                atomic_json(index, {"request_sha256": fingerprint, "result": result})
                atomic_json(version_file, {"revision": revision + 1})
                return result
            except BaseException:
                shutil.rmtree(candidate, ignore_errors=True)
                raise
        finally:
            lock.rmdir()


def stage_exact_patch(request: dict, *, credential: str, config, allowed_paths) -> dict:
    return ExactRepairWorkspace(config, allowed_paths=allowed_paths).stage_exact_patch(request, credential=credential)

# Source inspection is bounded and independent of Hub context/indexing.
_INSPECT_MAX_LINES = 80
_INSPECT_MAX_LINE_CHARS = 500
_INSPECT_MAX_ALLOWED_NAMES = 256
_SECRET_COMPONENTS = frozenset({
    ".git", ".ssh", ".env", "secrets", "secret", "credentials",
    "credential", "passwords", "password", "private", "tokens", "token",
})
_SECRET_SUFFIXES = (".key", ".pem", ".p12", ".pfx", ".kdbx")
_SECRET_BASENAMES = frozenset({"hub.key", "auth.key", ".env.local", ".env.production"})


def _inspectable_path(name: str) -> bool:
    """Never expose known secret names, even if mistakenly installed in the allowlist."""
    if not isinstance(name, str) or not name:
        return False
    parts = name.lower().split("/")
    return not (
        any(part in _SECRET_COMPONENTS or part.startswith(".env.") for part in parts)
        or parts[-1] in _SECRET_BASENAMES
        or any(marker in parts[-1] for marker in ("secret", "credential", "password", "api_key", "apikey", "token"))
        or parts[-1].endswith(_SECRET_SUFFIXES)
    )


def inspect_source(request: dict, *, credential: str, config, allowed_paths) -> dict:
    """Bounded read of installed allowlisted Hub source; never invokes Hub or writes."""
    authenticate(Path(config.auth_file), credential)
    if not isinstance(request, dict):
        raise ValueError("Inspection request object required")
    if not isinstance(allowed_paths, (tuple, list, set, frozenset)):
        raise ValueError("Installed allowed paths required")
    allowed = frozenset(allowed_paths)
    if not allowed or any(not isinstance(p, str) for p in allowed):
        raise ValueError("Installed allowed paths required")
    source = Path(config.hub_source).resolve()
    if "path" not in request:
        if request:
            raise ValueError("Path omitted: no range arguments permitted")
        names = [p for p in allowed if p not in PRODUCT_PATH_SCOPES and _inspectable_path(p)]
        if allowed.intersection(PRODUCT_PATH_SCOPES):
            names.extend(p.relative_to(source).as_posix() for scope in ("hub", "tests")
                         if (scope + "/**") in allowed and (source / scope).is_dir()
                         for p in (source / scope).rglob("*")
                         if p.is_file() and source_path_allowed(p.relative_to(source).as_posix(), allowed)
                         and _inspectable_path(p.relative_to(source).as_posix()))
        names = sorted(set(names))
        for name in names:
            exact_path(source, name)
        return {"allowed_paths": names[:_INSPECT_MAX_ALLOWED_NAMES],
                "truncated": len(names) > _INSPECT_MAX_ALLOWED_NAMES}
    if set(request) != {"path", "start_line", "line_count"}:
        raise ValueError("Exact source inspection request required")
    name = request["path"]
    if not source_path_allowed(name, allowed) or not _inspectable_path(name):
        raise ValueError("Source path not authorized for inspection")
    start = request["start_line"]
    count = request["line_count"]
    if type(start) is not int or not 1 <= start <= 1_000_000:
        raise ValueError("start_line outside bounded range")
    if type(count) is not int or not 1 <= count <= _INSPECT_MAX_LINES:
        raise ValueError("line_count outside bounded range")
    path = exact_path(source, name)
    if path.resolve() == Path(config.auth_file).resolve():
        raise ValueError("Credential file cannot be inspected")
    if not path.exists():
        return {"path": name, "exists": False, "sha256": None,
                "total_lines": 0, "lines": [], "truncated": False}
    if not path.is_file() or path.is_symlink():
        raise ValueError("Inspection only supports ordinary files")
    # Scan in fixed-size chunks. Neither a large file nor a very long line
    # gets accumulated in memory; only selected 500-character prefixes do.
    import codecs
    checksum = hashlib.sha256()
    decoder = codecs.getincrementaldecoder("utf-8")("strict")
    numbered = []
    clipped = False
    total_lines = 0
    column = 0
    prefix = []
    has_text = False
    final_delimiter = False
    previous_cr = False

    def end_line():
        nonlocal total_lines, clipped, column, prefix
        total_lines += 1
        if start <= total_lines < start + count:
            numbered.append({"line": total_lines, "text": "".join(prefix)})
            if column > _INSPECT_MAX_LINE_CHARS:
                clipped = True
        column = 0
        prefix = []

    def consume(characters):
        nonlocal column, has_text, final_delimiter, previous_cr
        for char in characters:
            if (ord(char) < 32 and char not in ("\t", "\r", "\n")) or ord(char) == 127:
                raise ValueError("Binary/control characters are not inspectable source text")
            has_text = True
            if char == "\n" and previous_cr:
                previous_cr = False
                continue
            previous_cr = char == "\r"
            if char in ("\r", "\n"):
                end_line()
                final_delimiter = True
                continue
            final_delimiter = False
            column += 1
            if start <= total_lines + 1 < start + count and len(prefix) < _INSPECT_MAX_LINE_CHARS:
                prefix.append(char)

    try:
        with path.open("rb") as handle:
            before = os.fstat(handle.fileno())
            while True:
                chunk = handle.read(65536)
                if not chunk:
                    break
                checksum.update(chunk)
                consume(decoder.decode(chunk, final=False))
            consume(decoder.decode(b"", final=True))
            after = os.fstat(handle.fileno())
    except UnicodeDecodeError as exc:
        raise ValueError("Source inspection supports UTF-8 text only") from exc
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError("Source changed during inspection")
    if has_text and not final_delimiter:
        end_line()
    return {"path": name, "exists": True, "sha256": checksum.hexdigest(),
            "total_lines": total_lines, "lines": numbered,
            "truncated": clipped or (total_lines > 0 and
                         (start > 1 or start - 1 + count < total_lines))}
