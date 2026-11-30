#!/usr/bin/env python3
"""Validate a voxel art contract before the first voxel is placed.

Usage:
    python3 scripts/check_voxel_contract.py path/to/contract.md
    cat contract.md | python3 scripts/check_voxel_contract.py -

Checks grid resolution, voxel budget, target screen size, signal signature,
edge policy, face value rule, palette count, decisions, and provenance.
"""

from __future__ import annotations

import pathlib
import re
import sys

REQUIRED_PHRASES = [
    "intent",
    "medium: voxel art",
    "grid resolution",
    "voxel budget",
    "target screen size",
    "silhouette signature",
    "edge policy",
    "face value rule",
    "palette count",
    "mirror decision",
    "duplication decision",
    "assumptions",
    "invariants",
    "edit authorization",
    "provenance: ai-assisted",
]

EDGE_POLICIES = {"stair-step", "chamfer"}
FACE_VALUE_RULES = {"directional light", "uniform", "palette rank"}

GRID_RE = re.compile(r"(?im)^\s*Grid resolution:\s*([0-9]+(?:\.[0-9]+)?)\s*$")
BUDGET_RE = re.compile(r"(?im)^\s*Voxel budget:\s*(\d+)\s*$")
TARGET_RE = re.compile(r"(?im)^\s*Target screen size:\s*(\d+)\s*(?:px|pixels)\b")
PALETTE_RE = re.compile(r"(?im)^\s*Palette count:\s*(\d+)\s*$")
FIELD_RE = re.compile(r"(?im)^\s*([A-Za-z][A-Za-z /+-]+):\s*(.+?)\s*$")


def _fields(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for match in FIELD_RE.finditer(text):
        result.setdefault(match.group(1).strip().lower(), match.group(2).strip())
    return result


def validate_contract(text: str) -> list[str]:
    """Return all contract violations."""
    errors: list[str] = []
    lowered = text.lower()

    for phrase in REQUIRED_PHRASES:
        if phrase not in lowered:
            errors.append(f"missing required decision: {phrase!r}")

    grid = GRID_RE.search(text)
    if not grid:
        errors.append("grid resolution must be a positive number, for example 'Grid resolution: 1'")
    elif float(grid.group(1)) <= 0:
        errors.append("grid resolution must be greater than zero")

    budget = BUDGET_RE.search(text)
    if not budget:
        errors.append("voxel budget must be an integer")
    elif int(budget.group(1)) < 1:
        errors.append("voxel budget must be positive")

    target = TARGET_RE.search(text)
    if not target:
        errors.append("target screen size must be a number followed by px")
    elif int(target.group(1)) < 1:
        errors.append("target screen size must be positive")

    fields = _fields(text)

    edge = fields.get("edge policy", "").lower()
    if edge not in EDGE_POLICIES:
        errors.append("edge policy must be stair-step or chamfer")

    face = fields.get("face value rule", "").lower()
    if face not in FACE_VALUE_RULES:
        errors.append("face value rule must be directional light, uniform, or palette rank")

    palette = PALETTE_RE.search(text)
    if not palette:
        errors.append("palette count must be an integer")
    else:
        count = int(palette.group(1))
        if not 1 <= count <= 256:
            errors.append("palette count must be from 1 to 256")

    if "ai-assisted" not in fields.get("provenance", "").lower():
        errors.append("provenance must state AI-assisted")

    return errors


def summary(text: str) -> str:
    grid = GRID_RE.search(text)
    budget = BUDGET_RE.search(text)
    target = TARGET_RE.search(text)
    palette = PALETTE_RE.search(text)
    fields = _fields(text)
    return (
        f"grid {grid.group(1) if grid else 'unknown'}, "
        f"budget {budget.group(1) if budget else 'unknown'}, "
        f"target {target.group(1) if target else 'unknown'}px, "
        f"palette {palette.group(1) if palette else 'unknown'}, "
        f"edge {fields.get('edge policy', 'unknown')}, "
        f"face {fields.get('face value rule', 'unknown')}"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 check_voxel_contract.py <contract.md|->", file=sys.stderr)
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
