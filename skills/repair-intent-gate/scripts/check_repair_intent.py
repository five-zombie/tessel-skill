#!/usr/bin/env python3
"""Validate a repair plan before any mutation.

Usage:
    python3 scripts/check_repair_intent.py path/to/plan.md
    cat plan.md | python3 scripts/check_repair_intent.py -

Checks request classification, locked hero view, face identity, backface
policy, forbidden operations for the class, and a before/after assertion.
"""

from __future__ import annotations

import pathlib
import re
import sys

CLASSES = {"surface/finish", "form/scale", "orientation", "composition"}

FORBIDDEN = {
    "surface/finish": {"rotate", "mirror", "scale", "duplicate", "move"},
    "form/scale": {"duplicate"},
    "orientation": set(),
    "composition": {"duplicate", "copy", "paste"},
}

FIELD_RE = re.compile(r"(?im)^\s*([A-Za-z][A-Za-z /-]+):\s*(.+?)\s*$")


def _fields(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for match in FIELD_RE.finditer(text):
        key = match.group(1).strip().lower()
        result.setdefault(key, match.group(2).strip())
    return result


def _operations(raw: str) -> list[str]:
    parts = re.split(r"[,/]|\band\b", raw, flags=re.IGNORECASE)
    return [part.strip().lower() for part in parts if part.strip()]


def _words(operation: str) -> set[str]:
    return set(re.findall(r"[a-z]+", operation.lower()))


def validate_plan(text: str) -> list[str]:
    """Return all gate violations."""
    errors: list[str] = []
    fields = _fields(text)

    required = [
        "request class",
        "hero view",
        "front face id",
        "visible faces from hero",
        "backface policy",
        "invariant",
        "planned operations",
        "assertion",
        "provenance",
    ]
    for key in required:
        if key not in fields:
            errors.append(f"missing required field: {key!r}")

    request_class = fields.get("request class", "").lower()
    if request_class not in CLASSES:
        errors.append("request class must be surface/finish, form/scale, orientation, or composition")

    policy = fields.get("backface policy", "").lower()
    if policy not in {"hidden", "intentional"}:
        errors.append("backface policy must be hidden or intentional")

    provenance = fields.get("provenance", "").lower()
    if "ai-assisted" not in provenance:
        errors.append("provenance must state AI-assisted")

    assertion = fields.get("assertion", "")
    if len(assertion) < 20 or not re.search(r"\b(hero|front|rear|facade)\b", assertion, re.IGNORECASE):
        errors.append("assertion must be a checkable sentence about the hero view or facade")

    operations = _operations(fields.get("planned operations", ""))
    if not operations:
        errors.append("planned operations must list at least one operation")
    elif request_class in FORBIDDEN:
        forbidden = FORBIDDEN[request_class]
        for operation in operations:
            hit = _words(operation) & forbidden
            if hit:
                errors.append(
                    f"class {request_class!r} forbids operation {operation!r} ({', '.join(sorted(hit))})"
                )

    return errors


def summary(text: str) -> str:
    fields = _fields(text)
    operations = _operations(fields.get("planned operations", ""))
    return (
        f"class {fields.get('request class', 'unknown')}, "
        f"operations {len(operations)}, "
        f"policy {fields.get('backface policy', 'unknown')}"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 check_repair_intent.py <plan.md|->", file=sys.stderr)
        return 2

    source = sys.argv[1]
    if source == "-":
        text = sys.stdin.read()
        label = "stdin"
    else:
        path = pathlib.Path(source)
        if not path.is_file():
            print(f"not a file: {source}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")
        label = str(path)

    errors = validate_plan(text)
    if errors:
        print(f"FAIL: {label}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {label} ({summary(text)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
