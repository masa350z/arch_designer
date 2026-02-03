"""Hook: deny edits if arch baseline is missing."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Dict


REQUIRED = [
    "arch/00-kernel.md",
    "arch/03-correspondence.json",
]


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


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    if payload.get("hook_event_name") != "PreToolUse":
        return 0
    if payload.get("tool_name") not in ("Edit", "Write"):
        return 0

    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()
    missing = [p for p in REQUIRED if not (project_dir / p).exists()]
    if missing:
        _deny(
            "Architecture baseline files are missing: "
            + ", ".join(missing)
            + ". Create them (or restore) before editing implementation."
        )
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
