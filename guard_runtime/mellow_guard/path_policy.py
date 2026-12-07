"""Installed product-source scopes; callers cannot change these rules."""
import re

PRODUCT_PATH_SCOPES = frozenset({"hub/**", "tests/**"})
PRODUCT_TEST_SCOPE = "test_*.py"
_SOURCE = re.compile(r"[A-Za-z0-9_./-]+\.(?:py|txt|md|json|toml|js|css|html)\Z")
_TEST = re.compile(r"test_[A-Za-z0-9_]{1,80}\.py\Z")


def source_path_allowed(path: str, installed: tuple[str, ...]) -> bool:
    if not isinstance(path, str) or not _SOURCE.fullmatch(path):
        return False
    parts = path.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return False
    if parts[0] not in ("hub", "tests") or len(parts) < 2:
        return False
    if path.startswith(("hub/guardian/", "hub/guard_runtime/")):
        return False
    return path in installed or (parts[0] + "/**") in installed


def allowed_test_target(target: str, installed: tuple[str, ...]) -> bool:
    return (isinstance(target, str) and bool(_TEST.fullmatch(target))
            and (target in installed or PRODUCT_TEST_SCOPE in installed))
