#!/usr/bin/env python3
"""Lint the pixel-craft-contract skill package.

Usage:
    python3 scripts/lint_skill.py [skill_root]
"""

from __future__ import annotations

import importlib.util
import pathlib
import re
import sys

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "references/grid-and-scale.md",
    "references/palette-discipline.md",
    "references/outline-and-dither.md",
    "references/pixel-tells.md",
    "references/pixel-audit-scorecard.md",
    "references/stop-condition-templates.md",
    "tests/README.md",
    "tests/icon.md",
    "tests/character-sprite.md",
    "tests/tile-set.md",
    "scripts/check_pixel_contract.py",
    "scripts/score_pixel_audit.py",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: pixel-craft-contract",
        "example sprites are never the standard",
        "Canvas size",
        "Target screen size",
        "Palette source",
        "Palette count",
        "Outline policy",
        "Dither policy",
        "nearest-neighbor",
        "1x",
        "Mirror decision",
        "Duplication decision",
        "Definition of done",
        "check_pixel_contract.py",
        "score_pixel_audit.py",
        "AI-assisted",
    ],
    "README.md": [
        "example sprites are never the standard",
        "check_pixel_contract.py",
        "score_pixel_audit.py",
        "icon.md",
        "character-sprite.md",
        "tile-set.md",
        "pixel-audit-scorecard.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "check_pixel_contract.py",
        "score_pixel_audit.py",
        "anti-aliasing",
        "AI-assisted",
    ],
    "references/grid-and-scale.md": [
        "Grid and Scale",
        "Canvas size",
        "nearest-neighbor",
        "No anti-aliasing",
        "Audit",
    ],
    "references/palette-discipline.md": [
        "Palette Discipline",
        "Palette source",
        "Palette count",
        "ramp",
        "Audit",
    ],
    "references/outline-and-dither.md": [
        "Outline and Dither",
        "Outline policy",
        "Dither policy",
        "causal",
        "Audit",
    ],
    "references/pixel-tells.md": [
        "Pixel Tells",
        "anti-aliasing",
        "Palette drift",
        "Rule of thumb",
    ],
    "references/pixel-audit-scorecard.md": [
        "Pixel Audit Scorecard",
        "Pass rule",
        "1x readability",
        "Target zoom read",
        "Palette + grid discipline",
        "Repair routing",
    ],
    "references/stop-condition-templates.md": [
        "Stop-Condition Templates",
        "Canvas size is missing",
        "Anti-aliasing is requested",
        "Example sprites are offered",
    ],
    "tests/README.md": [
        "Eval Set",
        "icon.md",
        "character-sprite.md",
        "tile-set.md",
        "check_pixel_contract.py",
    ],
    "tests/icon.md": [
        "Canvas size:",
        "Target screen size:",
        "Palette source:",
        "Palette count:",
        "Outline policy:",
        "Dither policy:",
        "Scale rule:",
        "Mirror decision:",
        "Duplication decision:",
        "1x readability:",
        "Target zoom read:",
        "Palette + grid discipline:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
    "tests/character-sprite.md": [
        "Canvas size:",
        "Target screen size:",
        "Palette source:",
        "Palette count:",
        "Outline policy:",
        "Dither policy:",
        "Scale rule:",
        "Mirror decision:",
        "Duplication decision:",
        "1x readability:",
        "Target zoom read:",
        "Palette + grid discipline:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
    "tests/tile-set.md": [
        "Canvas size:",
        "Target screen size:",
        "Palette source:",
        "Palette count:",
        "Outline policy:",
        "Dither policy:",
        "Scale rule:",
        "Mirror decision:",
        "Duplication decision:",
        "1x readability:",
        "Target zoom read:",
        "Palette + grid discipline:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
}

EVAL_FILES = [
    "tests/icon.md",
    "tests/character-sprite.md",
    "tests/tile-set.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,120}"
    r"(?:examples/|example\s+sprite|showcase\s+sprite|reference\s+screenshot)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"(?:examples/|example\s+sprite|showcase\s+sprite|reference\s+screenshot)"
    r"[^.\n]{0,80}\b(?:is|are)\b\s+(?:the\s+)?"
    r"(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"\b(?:not|never|no|do\s+not|avoid|forbidden)\b",
    re.IGNORECASE,
)


def _load_module(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
    errors: list[str] = []

    checker = None
    checker_path = root / "scripts" / "check_pixel_contract.py"
    if checker_path.is_file():
        checker = _load_module("check_pixel_contract", checker_path)

    scorer = None
    scorer_path = root / "scripts" / "score_pixel_audit.py"
    if scorer_path.is_file():
        scorer = _load_module("score_pixel_audit", scorer_path)

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"missing required file: {rel}")

    for rel, tokens in REQUIRED_TOKENS.items():
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8").lower()
        for token in tokens:
            if token.lower() not in text:
                errors.append(f"{rel}: missing required concept {token!r}")

    for md in sorted(root.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if EXTERNAL_LINK_RE.match(target.strip()):
                continue
            clean = target.split("#", 1)[0].strip()
            if not clean:
                continue
            if not (md.parent / clean).resolve().exists():
                errors.append(f"{md.relative_to(root)}: broken link {target!r}")
        for lineno, line in enumerate(text.splitlines(), 1):
            negated = bool(NEGATION_RE.search(line))
            if not negated and (POSITIVE_USE_RE.search(line) or EXAMPLE_IS_STANDARD_RE.search(line)):
                errors.append(f"{md.relative_to(root)}:{lineno}: example sprite treated as a standard")

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*pixel-craft-contract\s*$", text, re.MULTILINE):
            errors.append("SKILL.md: unexpected or missing skill name")
        if "Definition of done" in text:
            done_section = text.split("## Definition of done", 1)[1].split("\n## ", 1)[0]
            count = len(re.findall(r"^\d+\.\s", done_section, re.MULTILINE))
            if count != 10:
                errors.append(f"SKILL.md: definition of done has {count} items, expected 10")

    templates = root / "references" / "stop-condition-templates.md"
    if templates.is_file():
        text = templates.read_text(encoding="utf-8")
        triggers = len(re.findall(r"^\*\*Trigger:\*\*", text, re.MULTILINE))
        thens = len(re.findall(r"^\*\*Then:\*\*", text, re.MULTILINE))
        if triggers < 6 or thens < 6:
            errors.append(
                f"stop-condition-templates.md: expected at least 6 Trigger/Then pairs, got {triggers}/{thens}"
            )

    for rel in EVAL_FILES:
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for heading in ("Brief", "Step 0", "Craft contract", "Tool pass", "Audit", "Audit score"):
            if heading.lower() not in lowered:
                errors.append(f"{rel}: eval missing section {heading!r}")
        if "done check" not in lowered and "definition of done" not in lowered:
            errors.append(f"{rel}: eval missing done check")
        if checker is not None:
            for error in checker.validate_contract(text):
                errors.append(f"{rel}: {error}")
        if scorer is not None:
            for error in scorer.validate_score(text):
                errors.append(f"{rel}: {error}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(REQUIRED_FILES)} required files, {len(EVAL_FILES)} evals, links and concepts OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
