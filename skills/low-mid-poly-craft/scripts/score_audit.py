#!/usr/bin/env python3
"""Score a low-mid poly audit report before export.

Usage:
    python3 scripts/score_audit.py path/to/audit-report.md
    cat audit-report.md | python3 scripts/score_audit.py -

Required block:

    ## Audit score

    Target-size read: 88
    Target-size read evidence: silhouette reads at 200 px without texture help
    Turntable read: 82
    Turntable read evidence: hinge joint stays clean at 180 degrees
    Topology + budget: 94
    Topology + budget evidence: 1,180 tris, no n-gon at the hinge
    Verification: seen / user-confirmed / none

Weights are 40 / 30 / 30. Pass requires overall >= 80, every level >= 60,
and verification of seen or user-confirmed.
"""

from __future__ import annotations

import pathlib
import re
import sys

LEVELS = [
    ("Target-size read", 0.4),
    ("Turntable read", 0.3),
    ("Topology + budget", 0.3),
]

PASS_OVERALL = 80
MIN_LEVEL = 60
VERIFIED = {"seen", "user-confirmed"}

FIELD_PATTERNS = {
    "Target-size read": re.compile(r"(?im)^\s*Target-size read:\s*(\d{1,3})\s*$"),
    "Turntable read": re.compile(r"(?im)^\s*Turntable read:\s*(\d{1,3})\s*$"),
    "Topology + budget": re.compile(r"(?im)^\s*Topology\s*\+\s*Budget:\s*(\d{1,3})\s*$"),
    "Verification": re.compile(r"(?im)^\s*Verification:\s*([A-Za-z-]+)\s*$"),
}

EVIDENCE_PATTERNS = {
    "Target-size read": re.compile(r"(?im)^\s*Target-size read evidence:\s*(\S.{11,})\s*$"),
    "Turntable read": re.compile(r"(?im)^\s*Turntable read evidence:\s*(\S.{11,})\s*$"),
    "Topology + budget": re.compile(r"(?im)^\s*Topology\s*\+\s*budget evidence:\s*(\S.{11,})\s*$"),
}


def _values(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for name, pattern in FIELD_PATTERNS.items():
        match = pattern.search(text)
        if match:
            result[name] = match.group(1)
    return result


def overall_score(scores: dict[str, int]) -> int:
    """Compute the weighted overall score."""
    return round(sum(scores[name] * weight for name, weight in LEVELS))


def validate_score(text: str) -> list[str]:
    """Return all audit score violations."""
    errors: list[str] = []
    values = _values(text)
    scores: dict[str, int] = {}

    for name, _ in LEVELS:
        if name not in values:
            errors.append(f"missing audit field: {name!r}")
            continue
        score = int(values[name])
        if score > 100:
            errors.append(f"{name} must be from 0 to 100")
        scores[name] = score
        if score < MIN_LEVEL:
            errors.append(f"{name} is {score}, below the minimum of {MIN_LEVEL}")
        if not EVIDENCE_PATTERNS[name].search(text):
            errors.append(f"{name}: missing concrete evidence line")

    verification = values.get("Verification", "").lower()
    if not verification:
        errors.append("missing audit field: 'Verification'")
    elif verification not in VERIFIED | {"none"}:
        errors.append("Verification must be seen, user-confirmed, or none")
    elif verification == "none":
        errors.append("audit cannot be verified; seen or user-confirmed is required")

    if all(name in scores for name, _ in LEVELS):
        total = overall_score(scores)
        if total < PASS_OVERALL:
            errors.append(f"overall audit score {total} is below {PASS_OVERALL}")

    return errors


def summary(text: str) -> str:
    values = _values(text)
    scores = {name: int(values[name]) for name, _ in LEVELS if name in values and values[name].isdigit()}
    total = overall_score(scores) if len(scores) == len(LEVELS) else 0
    detail = ", ".join(f"{name} {values.get(name, '?')}" for name, _ in LEVELS)
    return (
        f"overall {total}/{PASS_OVERALL}, "
        f"minimum {MIN_LEVEL}, "
        f"verification {values.get('Verification', 'unknown')} ({detail})"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 score_audit.py <audit-report.md|->", file=sys.stderr)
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

    errors = validate_score(text)
    if errors:
        print(f"FAIL: {label}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {label} ({summary(text)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
