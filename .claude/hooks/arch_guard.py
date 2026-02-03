"""Hook: basic architecture drift guard.

- PostToolUse(Edit/Write): provide feedback; block if critical.
- Stop: block once (stop_hook_active=false) if critical; then allow to avoid loops.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple


def _json_out(obj: Dict[str, Any]) -> None:
    print(json.dumps(obj, ensure_ascii=False))


def _load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text(encoding="utf-8"))


def _audit(project_dir: Path) -> Tuple[List[str], List[str]]:
    """Return (critical, warning) issues."""
    critical: List[str] = []
    warning: List[str] = []

    corr = project_dir / "arch" / "03-correspondence.json"
    if not corr.exists():
        critical.append("Missing arch/03-correspondence.json")
        return critical, warning

    try:
        doc = _load_json(corr)
    except Exception as e:
        critical.append(f"Invalid JSON arch/03-correspondence.json ({e})")
        return critical, warning

    modules = doc.get("modules", [])
    if not isinstance(modules, list):
        critical.append("Schema: correspondence.modules must be a list")
        return critical, warning

    referenced_docs = set()
    for m in modules:
        dp = (m or {}).get("doc")
        mid = (m or {}).get("module_id", "<unknown>")
        if not dp:
            warning.append(f"Module has no doc field: module_id={mid}")
            continue
        referenced_docs.add(dp)
        if not (project_dir / dp).exists():
            critical.append(f"Missing MODULE.md referenced by correspondence: {dp} (module_id={mid})")

    # Orphan MODULE.md files
    all_module_docs = {str(p.relative_to(project_dir)).replace("\\", "/") for p in project_dir.glob("**/MODULE.md")}
    orphans = sorted(all_module_docs - referenced_docs)
    if orphans:
        warning.append(
            "Orphan MODULE.md not in correspondence: "
            + ", ".join(orphans[:20])
            + (" ..." if len(orphans) > 20 else "")
        )

    return critical, warning


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    event = payload.get("hook_event_name")
    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()

    critical, warning = _audit(project_dir)
    if not critical and not warning:
        return 0

    # Create a compact message
    lines = []
    if critical:
        lines.append("CRITICAL drift:")
        lines.extend([f"- {x}" for x in critical])
    if warning:
        lines.append("WARNING drift:")
        lines.extend([f"- {x}" for x in warning])

    msg = "\n".join(lines)

    if event == "PostToolUse":
        # Block only on critical (prompt Claude immediately)
        if critical:
            _json_out(
                {
                    "decision": "block",
                    "reason": "Architecture drift detected after file change. Fix high/mid docs before proceeding.",
                    "hookSpecificOutput": {
                        "hookEventName": "PostToolUse",
                        "additionalContext": msg,
                    },
                }
            )
        else:
            _json_out(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PostToolUse",
                        "additionalContext": msg,
                    }
                }
            )
        return 0

    if event == "Stop":
        # Prevent infinite loop: block only if not already active
        if payload.get("stop_hook_active") is True:
            return 0
        if critical:
            _json_out(
                {
                    "decision": "block",
                    "reason": "Architecture drift (critical) remains. Update correspondence/MODULE.md before finalizing.",
                }
            )
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
