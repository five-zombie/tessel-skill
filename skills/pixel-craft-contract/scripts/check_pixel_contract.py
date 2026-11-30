#!/usr/bin/env python3
"""Validate a pixel art contract before the first pixel is placed.

Usage:
    python3 scripts/check_pixel_contract.py path/to/contract.md
    cat contract.md | python3 scripts/check_pixel_contract.py -

Checks canvas size, target screen size, palette policy, outline policy,
dither policy, scale rule, decisions, and provenance.
"""

from __future__ import annotations

import pathlib
import re
import sys

REQUIRED_PHRASES = [
    "intent",
    "medium: pixel art",
    "canvas size",
    "target screen size",
    "palette source",
    "palette count",
    "outline policy",
    "dither policy",
    "scale rule",
    "silhouette signature",
    "mirror decision",
    "duplication decision",
    "assumptions",
    "invariants",
    "edit authorization",
    "provenance: ai-assisted",
]

PALETTE_SOURCES = {"fixed", "derived"}
OUTLINE_POLICIES = {"none", "selective", "complete"}
DITHER_POLICIES = {"causal", "none"}

CANVAS_RE = re.compile(r"(?im)^\s*Canvas size:\s*(\d+)\s*[x×]\s*(\d+)\s*(?:px)?\s*$")
TARGET_RE = re.compile(r"(?im)^\s*Target screen size:\s*(\d+)\s*(?:px|pixels)\b")
PALETTE_COUNT_RE = re.compile(r"(?im)^\s*Palette count:\s*(\d+)\s*$")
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

    canvas = CANVAS_RE.search(text)
    if not canvas:
        errors.append("canvas size must be WxH px, for example '32x32 px'")
    else:
        width, height = int(canvas.group(1)), int(canvas.group(2))
        if width < 1 or height < 1:
            errors.append("canvas dimensions must be positive integers")

    target = TARGET_RE.search(text)
    if not target:
        errors.append("target screen size must be a number followed by px")
    elif int(target.group(1)) < 1:
        errors.append("target screen size must be positive")

    fields = _fields(text)

    source = fields.get("palette source", "").lower()
    if source not in PALETTE_SOURCES:
        errors.append("palette source must be fixed or derived")

    count_match = PALETTE_COUNT_RE.search(text)
    if not count_match:
        errors.append("palette count must be an integer")
    else:
        count = int(count_match.group(1))
        if not 1 <= count <= 256:
            errors.append("palette count must be from 1 to 256")

    outline = fields.get("outline policy", "").lower()
    if outline not in OUTLINE_POLICIES:
        errors.append("outline policy must be none, selective, or complete")

    dither = fields.get("dither policy", "").lower()
    if dither not in DITHER_POLICIES:
        errors.append("dither policy must be causal or none")

    scale = fields.get("scale rule", "").lower()
    if "nearest" not in scale or "anti-aliasing" not in scale:
        errors.append("scale rule must state nearest-neighbor only and no anti-aliasing")

    if "ai-assisted" not in fields.get("provenance", "").lower():
        errors.append("provenance must state AI-assisted")

    return errors


def summary(text: str) -> str:
    canvas = CANVAS_RE.search(text)
    target = TARGET_RE.search(text)
    count = PALETTE_COUNT_RE.search(text)
    fields = _fields(text)
    canvas_text = f"{canvas.group(1)}x{canvas.group(2)}" if canvas else "unknown"
    target_text = target.group(1) if target else "unknown"
    return (
        f"canvas {canvas_text}, target {target_text}px, "
        f"palette {count.group(1) if count else 'unknown'} ({fields.get('palette source', 'unknown')}), "
        f"outline {fields.get('outline policy', 'unknown')}, "
        f"dither {fields.get('dither policy', 'unknown')}"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 check_pixel_contract.py <contract.md|->", file=sys.stderr)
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
