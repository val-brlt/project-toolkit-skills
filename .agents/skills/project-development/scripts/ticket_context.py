#!/usr/bin/env python3
"""Read-only local ticket handoff; remote readiness must be checked separately."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

SKILL = Path(__file__).resolve().parents[1]
VALIDATOR = SKILL.parent / "project-planning/scripts/validate_contract.py"


def context(contract: Path, docs_root: Path, selector: str) -> dict:
    root = docs_root.resolve(strict=True)
    path = contract.resolve(strict=True)
    path.relative_to(root)
    raw = path.read_bytes()
    data = json.loads(raw)
    spec = importlib.util.spec_from_file_location("toolkit_planning_checks", VALIDATOR)
    if spec is None or spec.loader is None:
        raise ValueError("Planning validator unavailable")
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    errors = validator.validate(data, root)
    if errors:
        raise ValueError("; ".join(errors))
    if not data["handoff"]["development_ready"]:
        raise ValueError("Planning handoff is not development_ready")
    selector = selector.removeprefix("#")
    matches = [
        t for t in data["tickets"]
        if t["key"] == selector or str((t["issue"] or {}).get("number")) == selector
    ]
    if len(matches) != 1:
        raise ValueError("Select exactly one known ticket key or issue number")
    ticket = matches[0]
    if not ticket["agent_ready"] or not ticket["issue"]:
        raise ValueError("Ticket is not agent_ready or has no published issue")
    releases = data["delivery"]["releases"]
    active = sorted(
        (r["version"] for r in releases if r["status"] == "planned"),
        key=lambda v: tuple(map(int, v.split("."))),
    )
    if not active or ticket["version"] != active[0]:
        raise ValueError("Ticket is not in the nearest planned release")
    by_key = {t["key"]: t for t in data["tickets"]}
    dependencies = [
        {"key": k, "issue": by_key[k]["issue"]}
        for k in ticket["depends_on"]
    ]
    return {
        "schema_version": "1.0",
        "scope_id": data["delivery"]["scope"]["id"],
        "plan_path": path.relative_to(root).as_posix(),
        "plan_sha256": hashlib.sha256(raw).hexdigest(),
        "tracker": data["tracker"],
        "approval": data["approval"],
        "publication": data["publication"],
        "ticket": ticket,
        "ticket_marker": "<!-- project-toolkit:ticket:"
        + data["delivery"]["scope"]["id"] + ":" + ticket["key"] + " -->",
        "sources": data["sources"],
        "items": [i for i in data["delivery"]["items"] if i["ref"] in ticket["item_refs"]],
        "changes": [
            c for r in releases if r["version"] == ticket["version"]
            for c in r["changes"] if c["id"] in ticket["change_refs"]
        ],
        "dependencies_to_verify": dependencies,
        "external_blockers_to_verify": ticket["external_blockers"],
        "local_checks_passed": True,
        "remote_readiness": "unverified",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--docs-root", type=Path, required=True)
    parser.add_argument("--ticket", required=True)
    args = parser.parse_args()
    try:
        result = context(args.contract, args.docs_root, args.ticket)
    except (OSError, ValueError, ImportError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())

