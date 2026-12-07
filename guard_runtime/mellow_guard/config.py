"""Immutable installed Guard configuration. Never derive privilege from requests."""
from __future__ import annotations
from dataclasses import dataclass
import os
import re
from pathlib import Path
import sys
from .path_policy import PRODUCT_PATH_SCOPES, PRODUCT_TEST_SCOPE


def _directory(value: str) -> Path:
    if not value:
        raise ValueError("An absolute installed path is required")
    path = Path(value).expanduser()
    if not path.is_absolute() or path.is_symlink():
        raise ValueError("Guard paths must be absolute, not symlinks")
    return path.resolve()


@dataclass(frozen=True)
class GuardConfig:
    home: Path
    hub_root: Path
    hub_source: Path
    hub_python: Path
    staging_root: Path
    auth_file: Path
    allowed_paths: tuple[str, ...] = ()
    allowed_test_targets: tuple[str, ...] = ()
    test_python: Path | None = None
    bind: str = "127.0.0.1"
    port: int = 8898
    hub_port: int = 8876
    gateway_port: int = 8897
    guard_version: str = "1.0-contract"

    def __post_init__(self):
        values = ("home", "hub_root", "hub_source", "hub_python",
                  "staging_root", "auth_file")
        for field in values:
            path = Path(getattr(self, field))
            if not path.is_absolute() or path.is_symlink():
                raise ValueError("Installed Guard paths must be absolute and not linked")
        if self.test_python is not None:
            if (not self.test_python.is_absolute() or self.test_python.is_symlink()
                or not self.test_python.is_file()):
                raise ValueError("Installed independent test Python required")
            if self.test_python.resolve() == self.hub_python.resolve():
                raise ValueError("Independent test Python must differ from Hub Python")
        for path in self.allowed_paths:
            if path in PRODUCT_PATH_SCOPES:
                continue
            if (not isinstance(path, str) or not path.startswith(("hub/", "tests/"))
                or path.startswith(("hub/guardian/", "hub/guard_runtime/"))
                or not re.fullmatch(r"[A-Za-z0-9_./-]+", path)
                or any(p in ("", ".", "..") for p in path.split("/"))
                or not path.endswith((".py", ".txt", ".md", ".json", ".toml", ".js", ".css", ".html"))):
                raise ValueError("Unsafe installed repair path allowlist")
        for target in self.allowed_test_targets:
            if target == PRODUCT_TEST_SCOPE:
                continue
            if (not isinstance(target, str) or not re.fullmatch(r"test_[A-Za-z0-9_]+\.py", target)):
                raise ValueError("Unsafe installed pinned test target")
        if len(set(self.allowed_paths))!=len(self.allowed_paths) or len(set(self.allowed_test_targets))!=len(self.allowed_test_targets):
            raise ValueError("Installed repair policy contains duplicate entries")
        if self.bind != "127.0.0.1":
            raise ValueError("Standalone Guard must be bound to loopback")
        if any(type(x) is not int or not 1024 <= x <= 65535
               for x in (self.port, self.hub_port, self.gateway_port)):
            raise ValueError("Invalid fixed listening ports")
        if len({self.port, self.hub_port, self.gateway_port}) != 3:
            raise ValueError("Guard and Hub ports must not overlap")
        source = self.hub_source.resolve()
        home = self.home.resolve()
        staging = self.staging_root.resolve()
        if home.is_relative_to(source) or source.is_relative_to(home):
            raise ValueError("Guard installation cannot overlap replaceable Hub source")
        if staging.is_relative_to(source) or source.is_relative_to(staging):
            raise ValueError("Candidate staging cannot overlap live Hub source")
        auth = self.auth_file.resolve()
        if auth.is_relative_to(source):
            raise ValueError("Guard authentication secret cannot live inside Hub source")
        if not self.hub_python.is_file():
            raise ValueError("Configured, installed Hub interpreter not found")
        if not self.auth_file.is_file() or self.auth_file.is_symlink():
            raise ValueError("Installed Guard credential file is required")

    @classmethod
    def from_env(cls, env=None):
        """C's installer supplies fixed values; MCP clients cannot override them."""
        env = os.environ if env is None else env
        home = env.get("MELLOW_GUARD_HOME") or str(
            Path(env.get("PROGRAMDATA") or Path.home()) / "MellowGuard")
        needed = ["MELLOW_GUARD_HUB_ROOT", "MELLOW_GUARD_HUB_SOURCE",
                  "MELLOW_GUARD_HUB_PYTHON", "MELLOW_GUARD_STAGING_ROOT"]
        absent = [name for name in needed if not env.get(name)]
        if absent:
            raise ValueError("Missing Guard installation settings: " + ", ".join(absent))
        return cls(
            home=_directory(home),
            hub_root=_directory(env["MELLOW_GUARD_HUB_ROOT"]),
            hub_source=_directory(env["MELLOW_GUARD_HUB_SOURCE"]),
            hub_python=_directory(env["MELLOW_GUARD_HUB_PYTHON"]),
            staging_root=_directory(env["MELLOW_GUARD_STAGING_ROOT"]),
            auth_file=_directory(env.get("MELLOW_GUARD_AUTH_FILE")
                                 or str(Path(home) / "state" / "auth.key")),
            allowed_paths=tuple(x for x in env.get("MELLOW_GUARD_ALLOWED_PATHS", "").split(";") if x),
            allowed_test_targets=tuple(x for x in env.get("MELLOW_GUARD_ALLOWED_TEST_TARGETS", "").split(";") if x),
            test_python=_directory(env["MELLOW_GUARD_TEST_PYTHON"]) if env.get("MELLOW_GUARD_TEST_PYTHON") else None,
            bind=env.get("MELLOW_GUARD_BIND", "127.0.0.1"),
            port=int(env.get("MELLOW_GUARD_PORT", "8898")),
            hub_port=int(env.get("MELLOW_GUARD_HUB_PORT", "8876")),
            gateway_port=int(env.get("MELLOW_GUARD_GATEWAY_PORT", "8897")),
            guard_version=env.get("MELLOW_GUARD_VERSION", "1.0-contract"),
        )
