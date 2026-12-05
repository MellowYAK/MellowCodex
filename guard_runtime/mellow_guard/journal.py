"""Crash-aware, atomic, independent journal with one cross-process admission lock."""
from __future__ import annotations
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import time
import uuid

_ID = re.compile(r"[a-f0-9]{32}\Z")
_HEX = re.compile(r"[a-f0-9]{64}\\Z")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\\\" in relative:
        raise ValueError("Unsafe relative path")
    part = Path(relative)
    if (part.is_absolute() or ":" in relative or "\\\\" in relative
        or any(p in ("", ".", "..") for p in relative.split("/"))):
        raise ValueError("Unsafe relative path")
    base = Path(root).resolve()
    path = base.joinpath(*relative.split("/"))
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or (hasattr(item, "is_junction") and item.is_junction()):
            raise ValueError("Linked Guard path forbidden")
    if not path.resolve().is_relative_to(base):
        raise ValueError("Path escaped configured Guard root")
    return path


def write_bytes_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    try:
        with temp.open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def write_json_atomic(path: Path, payload: dict) -> None:
    write_bytes_atomic(path, json.dumps(payload, sort_keys=True, ensure_ascii=False).encode())


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


@contextmanager
def admission_lock(path: Path):
    """One independent OS lock. Never rely on the replaceable Hub database."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as handle:
        if handle.tell() == 0:
            handle.write(b"0")
            handle.flush()
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as error:
                raise RuntimeError("Another Guard operation holds admission") from error
            try:
                yield
            finally:
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as error:
                raise RuntimeError("Another Guard operation holds admission") from error
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)


class GuardJournal:
    def __init__(self, home: Path):
        self.home = Path(home)
        self.updates = self.home / "updates"
        self.updates.mkdir(parents=True, exist_ok=True)
        self.lock_path = self.home / "state" / "admission.lock"
        self.request_path = self.home / "state" / "request-index.json"
        self.request_path.parent.mkdir(parents=True, exist_ok=True)

    def lock(self):
        return admission_lock(self.lock_path)

    def location(self, update_id: str) -> Path:
        if not isinstance(update_id, str) or not _ID.fullmatch(update_id):
            raise ValueError("Invalid update ID")
        directory = self.updates / update_id
        if directory.is_symlink() or (hasattr(directory, "is_junction") and directory.is_junction()):
            raise ValueError("Linked Guard journal")
        return directory

    def request_index(self) -> dict:
        return read_json(self.request_path) if self.request_path.exists() else {}

    def set_request(self, request_id: str, fingerprint: str, update_id: str) -> None:
        entries = self.request_index()
        prior = entries.get(request_id)
        if prior and prior != {"fingerprint": fingerprint, "update_id": update_id}:
            raise ValueError("Prepare request identity conflict")
        entries[request_id] = {"fingerprint": fingerprint, "update_id": update_id}
        write_json_atomic(self.request_path, entries)

    def create(self, manifest: dict, snapshots: dict) -> dict:
        update_id = manifest["update_id"]
        folder = self.location(update_id)
        folder.mkdir(exist_ok=False)
        for relative, versions in snapshots.items():
            for version, blob in versions.items():
                write_bytes_atomic(safe(folder / version, relative), blob)
        write_json_atomic(folder / "manifest.json", manifest)
        first = {"update_id": update_id, "state": "PREPARED", "at": time.time(),
                 "activation_request_id": None, "recovery_request_id": None,
                 "guard_version": manifest["guard_version"]}
        write_json_atomic(folder / "status.json", first)
        return first

    def verified_manifest(self, update_id: str) -> dict:
        folder = self.location(update_id)
        manifest = read_json(folder / "manifest.json")
        if manifest.get("update_id") != update_id:
            raise ValueError("Guard journal identity mismatch")
        for change in manifest["changes"]:
            rel = change["path"]
            for version, digest in (("new", change["new"]), ("old", change["old"])):
                if digest is not None:
                    contents = safe(folder / version, rel).read_bytes()
                    if sha(contents) != digest:
                        raise ValueError("Guard journal bytes have changed")
        return manifest

    def status(self, update_id: str) -> dict:
        self.verified_manifest(update_id)
        return read_json(self.location(update_id) / "status.json")

    def record(self, update_id: str, state: str, **extra) -> dict:
        folder = self.location(update_id)
        old = read_json(folder / "status.json")
        result = dict(old, state=state, at=time.time(), **extra)
        write_json_atomic(folder / "status.json", result)
        return result
