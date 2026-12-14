"""Check a local task contract or its completed evidence without running commands."""

import argparse
import json
from pathlib import Path


def unique_fields(pairs):
    fields = {}
    for name, value in pairs:
        if not name.strip() or name in fields:
            raise ValueError(f"Empty or duplicate field: {name!r}")
        fields[name] = value
    return fields


def require_text(record, fields, location):
    if not isinstance(record, dict):
        raise ValueError(f"{location} must be an object")
    for field in fields:
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{location}.{field} needs text")


def check(task, plan):
    require_text(task, ("goal", "inputs", "output", "constraints"), "task")
    criteria = task.get("done_when")
    if not isinstance(criteria, dict) or not criteria:
        raise ValueError("done_when needs at least one named check")
    for name, item in criteria.items():
        location = f"done_when.{name}"
        require_text(item, ("check", "expected"), location)
        if not plan:
            require_text(item, ("observed", "evidence"), location)
            if item["observed"] != item["expected"]:
                raise ValueError(f"{location}: expected {item['expected']!r}, observed {item['observed']!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--plan", action="store_true", help="Check only the contract before edits.")
    args = parser.parse_args()
    try:
        task = json.loads(args.record.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        check(task, args.plan)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("Task contract OK" if args.plan else "Task evidence OK")


if __name__ == "__main__":
    main()
