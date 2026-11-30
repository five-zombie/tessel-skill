#!/usr/bin/env python3
"""Validate a low-mid poly craft contract before modeling starts.

Usage:
    python3 scripts/check_contract.py path/to/contract.md
    cat contract.md | python3 scripts/check_contract.py -

Checks required decision fields, budget/allocation consistency, target screen
size, provenance, and the edge map table from references/edge-map-template.md.
"""

from __future__ import annotations

import pathlib
import re
import sys

REQUIRED_PHRASES = [
    "intent",
    "medium: low-mid poly",
    "budget allocation",
    "target screen size",
    "silhouette signature",
    "facet hierarchy",
    "edge strategy",
    "material count",
    "topology rules",
    "assumptions",
    "source of truth",
    "mirror decision",
    "duplication decision",
    "references",
    "invariants",
    "edit authorization",
    "provenance: ai-assisted",
]

BUDGET_RE = re.compile(
    r"(?im)^(?:medium|budget)[^\n]*?(\d[\d,\s]*)\s*(?:triangles|tris|quads)\b"
)
TARGET_SIZE_RE = re.compile(r"(?im)^target screen size[^\n]*?:\s*(\d+)\s*(?:px|pixels)\b")
ALLOCATION_RE = re.compile(r"(?im)^budget allocation:\s*(.+)$")
PAIR_RE = re.compile(r"([A-Za-z][A-Za-z /_-]*?)\s+(\d+)\b")
EDGE_HEADING_RE = re.compile(r"(?im)^\s*##\s+edge map\s*$")
EDGE_COLUMNS = ["region", "hard/smooth", "bevel width", "normal strategy", "material"]
ALLOWED_EDGE_MODES = {"hard", "smooth", "mixed"}


def _number(raw: str) -> int:
    return int("".join(ch for ch in raw if ch.isdigit()))


def _parse_edge_rows(text: str) -> tuple[list[str], list[list[str]]]:
    errors: list[str] = []
    match = EDGE_HEADING_RE.search(text)
    if not match:
        return ["missing '## Edge map' section"], []

    rest = text[match.end():]
    next_heading = re.search(r"(?m)^##\s+", rest)
    if next_heading:
        rest = rest[: next_heading.start()]

    lines = [line.strip() for line in rest.splitlines() if line.strip().startswith("|")]
    if len(lines) < 3:
        return ["edge map needs a header, separator, and at least one data row"], []

    header = [cell.strip().lower() for cell in lines[0].strip("|").split("|")]
    for column in EDGE_COLUMNS:
        if column not in header:
            errors.append(f"edge map missing column {column!r}")

    rows = []
    for line in lines[2:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != len(EDGE_COLUMNS):
            errors.append(f"edge map row has {len(cells)} cells, expected {len(EDGE_COLUMNS)}: {line!r}")
            continue
        rows.append(cells)

    if not rows:
        errors.append("edge map has no data rows")
        return errors, rows

    for index, cells in enumerate(rows, 2):
        region, mode, bevel, normal, material = cells
        if not region:
            errors.append(f"edge map row {index}: empty region")
        if mode.lower() not in ALLOWED_EDGE_MODES:
            errors.append(f"edge map row {index}: hard/smooth must be hard, smooth, or mixed")
        if not bevel:
            errors.append(f"edge map row {index}: bevel width must be 'none' or a concrete value")
        if not normal:
            errors.append(f"edge map row {index}: normal strategy must not be empty")
        if not material:
            errors.append(f"edge map row {index}: material must not be empty")

    return errors, rows


def validate_contract(text: str) -> list[str]:
    """Return all contract violations."""
    errors: list[str] = []
    lowered = text.lower()

    for phrase in REQUIRED_PHRASES:
        if phrase not in lowered:
            errors.append(f"missing required decision: {phrase!r}")

    budget_match = BUDGET_RE.search(text)
    if not budget_match:
        errors.append("budget must state a numeric triangle/quad cap (for example '1,200 triangles max')")
        budget = None
    else:
        budget = _number(budget_match.group(1))

    size_match = TARGET_SIZE_RE.search(text)
    if not size_match:
        errors.append("target screen size must be a number followed by px (for example '200 px')")

    allocation_match = ALLOCATION_RE.search(text)
    if not allocation_match:
        errors.append("missing 'Budget allocation:' line")
        allocated = 0
    else:
        pairs = PAIR_RE.findall(allocation_match.group(1))
        if not pairs:
            errors.append("budget allocation needs 'label number' pairs separated by /")
        allocated = sum(int(value) for _, value in pairs)
        if budget is not None and allocated > budget:
            errors.append(f"allocated {allocated} exceeds budget {budget}")

    edge_errors, rows = _parse_edge_rows(text)
    errors.extend(edge_errors)

    return errors


def summary(text: str) -> str:
    budget_match = BUDGET_RE.search(text)
    allocation_match = ALLOCATION_RE.search(text)
    budget = _number(budget_match.group(1)) if budget_match else 0
    pairs = PAIR_RE.findall(allocation_match.group(1)) if allocation_match else []
    allocated = sum(int(value) for _, value in pairs)
    _, rows = _parse_edge_rows(text)
    return f"budget {budget}, allocated {allocated}, edge map {len(rows)} rows"


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 check_contract.py <contract.md|->", file=sys.stderr)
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

    errors = validate_contract(text)
    if errors:
        print(f"FAIL: {label}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {label} ({summary(text)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
