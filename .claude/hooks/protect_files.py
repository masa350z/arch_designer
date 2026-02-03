"""Hook: deny editing sensitive/generated files (language/framework agnostic)."""

from __future__ import annotations

import fnmatch
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional


DENY_GLOBS = [
    ".env",
    ".env.*",
    "**/*.pem",
    "**/*.key",
    "**/id_rsa",
    "**/id_ed25519",
    "**/.ssh/**",
    "**/secrets/**",
    "**/credentials/**",
    "**/.git/**",
    "**/node_modules/**",
    "**/dist/**",
    "**/build/**",
    "**/vendor/**",
]

# Optional: comma-separated extra globs via env
EXTRA = os.environ.get("ARCH_PROTECT_EXTRA", "").strip()
if EXTRA:
    DENY_GLOBS.extend([g.strip() for g in EXTRA.split(",") if g.strip()])


def _json_out(obj: Dict[str, Any]) -> None:
    print(json.dumps(obj, ensure_ascii=False))


def _deny(reason: str) -> None:
    _json_out(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        }
    )


def _normalize_path(p: str, project_dir: Path) -> Optional[str]:
    """Normalize tool file path to project-relative posix path."""
    if not p:
        return None
    pp = Path(p)
    try:
        if pp.is_absolute():
            rel = pp.relative_to(project_dir)
        else:
            rel = (project_dir / pp).resolve().relative_to(project_dir.resolve())
    except Exception:
        return None
    return str(rel).replace("\\", "/")


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    if payload.get("hook_event_name") != "PreToolUse":
        return 0
    tool = payload.get("tool_name")
    if tool not in ("Edit", "Write"):
        return 0

    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("path") or ""

    rel = _normalize_path(file_path, project_dir)
    if rel is None:
        # Outside project or unknown -> deny to be safe
        _deny(f"Refuse editing unknown/outside path: {file_path}")
        return 0

    for g in DENY_GLOBS:
        if fnmatch.fnmatch(rel, g):
            _deny(f"Refuse editing protected path: {rel} (matched {g})")
            return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
