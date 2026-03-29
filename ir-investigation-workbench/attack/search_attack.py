#!/usr/bin/env python3
import argparse
import json
import os
import sys
from typing import Any


def load_objects(path: str) -> list[dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("objects", [])


def get_external_ids(obj: dict[str, Any]) -> list[str]:
    refs = obj.get("external_references") or []
    ids = []
    for ref in refs:
        ext_id = ref.get("external_id")
        if ext_id:
            ids.append(ext_id)
    return ids


def text_blob(obj: dict[str, Any]) -> str:
    parts = [
        obj.get("type", ""),
        obj.get("name", ""),
        obj.get("description", ""),
        " ".join(get_external_ids(obj)),
        " ".join(obj.get("aliases") or []),
        " ".join(obj.get("x_mitre_aliases") or []),
    ]
    return "\n".join(parts).lower()


def summarize(obj: dict[str, Any]) -> dict[str, Any]:
    return {
        "type": obj.get("type"),
        "id": obj.get("id"),
        "name": obj.get("name"),
        "external_ids": get_external_ids(obj),
        "x_mitre_domains": obj.get("x_mitre_domains"),
        "revoked": obj.get("revoked", False),
        "deprecated": obj.get("x_mitre_deprecated", False),
        "description": obj.get("description", "")[:600],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Search local MITRE ATT&CK STIX JSON files.")
    parser.add_argument("--file", required=True, help="Path to enterprise/ics ATT&CK JSON")
    parser.add_argument("--query", help="Case-insensitive substring query")
    parser.add_argument("--id", help="External ATT&CK ID such as T1059 or TA0002")
    parser.add_argument("--type", help="STIX object type filter, e.g. attack-pattern")
    parser.add_argument("--limit", type=int, default=10, help="Maximum results to print")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"File not found: {args.file}", file=sys.stderr)
        return 1

    objects = load_objects(args.file)
    query = (args.query or "").lower()
    wanted_id = (args.id or "").upper()
    wanted_type = args.type

    results = []
    for obj in objects:
        if wanted_type and obj.get("type") != wanted_type:
            continue

        ext_ids = [x.upper() for x in get_external_ids(obj)]
        if wanted_id and wanted_id not in ext_ids:
            continue

        if query and query not in text_blob(obj):
            continue

        if not wanted_id and not query and not wanted_type:
            continue

        results.append(summarize(obj))
        if len(results) >= args.limit:
            break

    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
