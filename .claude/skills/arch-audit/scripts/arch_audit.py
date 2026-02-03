"""Architecture consistency audit (language/framework agnostic).

* Checks correspondence file existence and basic schema.
* Verifies MODULE.md coverage and mapping symmetry.
* Scans for orphan MODULE.md not referenced in correspondence.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def _print(msg: str) -> None:
    """Print helper."""
    print(msg)


def _load_json(path: Path) -> dict:
    """Load JSON file.

    Args:
        path (Path): Path to json.

    Returns:
        dict: Parsed JSON.

    Raises:
        ValueError: If JSON is invalid.
        FileNotFoundError: If missing.
    """
    data = path.read_text(encoding="utf-8")
    return json.loads(data)


def main(argv: list[str]) -> int:
    """Run audit.

    Args:
        argv (list[str]): CLI args.

    Returns:
        int: Exit code (0 ok, 1 issues).

    """
    root = Path.cwd()
    corr = root / "arch" / "03-correspondence.json"
    issues: list[str] = []
    warns: list[str] = []

    if not corr.exists():
        issues.append("Missing: arch/03-correspondence.json")
    else:
        try:
            doc = _load_json(corr)
        except Exception as e:
            issues.append(f"Invalid JSON: arch/03-correspondence.json ({e})")
            doc = {}
        modules = doc.get("modules", [])
        if not isinstance(modules, list):
            issues.append("Schema: modules must be a list")
            modules = []

        # Check referenced module docs exist
        for m in modules:
            doc_path = (m or {}).get("doc")
            mid = (m or {}).get("module_id")
            if not doc_path:
                warns.append(f"Module missing doc field: {mid}")
                continue
            p = root / doc_path
            if not p.exists():
                issues.append(f"Missing MODULE.md: {doc_path} (module_id={mid})")

    # Scan for MODULE.md files not in correspondence
    all_module_docs = {str(p.relative_to(root)).replace("\\", "/") for p in root.glob("**/MODULE.md")}
    referenced = set()
    if corr.exists():
        try:
            doc = _load_json(corr)
            for m in doc.get("modules", []) or []:
                dp = (m or {}).get("doc")
                if dp:
                    referenced.add(dp)
        except Exception:
            pass

    orphans = sorted(all_module_docs - referenced)
    if orphans:
        warns.append("Orphan MODULE.md (not in correspondence): " + ", ".join(orphans[:20]) + (" ..." if len(orphans) > 20 else ""))

    if issues:
        _print("CRITICAL:")
        for x in issues:
            _print(f"- {x}")
    if warns:
        _print("WARNING:")
        for x in warns:
            _print(f"- {x}")

    if not issues and not warns:
        _print("OK: No drift detected (basic checks).")
        return 0

    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
