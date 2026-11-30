#!/usr/bin/env python3
"""Lint the voxel-craft-contract skill package.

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
    "references/volume-and-budget.md",
    "references/grid-and-chamfer.md",
    "references/face-value-and-palette.md",
    "references/voxel-tells.md",
    "references/voxel-audit-scorecard.md",
    "references/voxel-to-poly.md",
    "references/stop-condition-templates.md",
    "tests/README.md",
    "tests/prop.md",
    "tests/character.md",
    "tests/structure.md",
    "scripts/check_voxel_contract.py",
    "scripts/score_voxel_audit.py",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: voxel-craft-contract",
        "example builds are never the standard",
        "Grid resolution",
        "Voxel budget",
        "Target screen size",
        "Silhouette signature",
        "Edge policy",
        "Face value rule",
        "Palette count",
        "Mirror decision",
        "Duplication decision",
        "Definition of done",
        "check_voxel_contract.py",
        "score_voxel_audit.py",
        "AI-assisted",
    ],
    "README.md": [
        "example builds are never the standard",
        "check_voxel_contract.py",
        "score_voxel_audit.py",
        "prop.md",
        "character.md",
        "structure.md",
        "voxel-audit-scorecard.md",
        "voxel-to-poly.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "check_voxel_contract.py",
        "score_voxel_audit.py",
        "sub-voxel",
        "AI-assisted",
    ],
    "references/volume-and-budget.md": [
        "Volume and Budget",
        "Voxel budget",
        "Repair order when over budget",
        "Audit",
    ],
    "references/grid-and-chamfer.md": [
        "Grid and Chamfer",
        "Grid resolution",
        "stair-step",
        "chamfer",
        "Audit",
    ],
    "references/face-value-and-palette.md": [
        "Face Value and Palette",
        "Face value rule",
        "directional light",
        "palette rank",
        "Audit",
    ],
    "references/voxel-tells.md": [
        "Voxel Tells",
        "Scatter and broken volume",
        "Shading and palette failure",
        "Rule of thumb",
    ],
    "references/voxel-audit-scorecard.md": [
        "Voxel Audit Scorecard",
        "Pass rule",
        "Target-size read",
        "Rotation read",
        "Grid + voxel budget",
        "Repair routing",
    ],
    "references/voxel-to-poly.md": [
        "Voxel to Poly",
        "Handoff block",
        "Target mesh budget",
        "Audit gate",
    ],
    "references/stop-condition-templates.md": [
        "Stop-Condition Templates",
        "Grid resolution is missing",
        "Voxel budget is missing",
        "Sub-voxel detail is requested",
        "Example builds are offered",
    ],
    "tests/README.md": [
        "Eval Set",
        "prop.md",
        "character.md",
        "structure.md",
        "check_voxel_contract.py",
    ],
    "tests/prop.md": [
        "Grid resolution:",
        "Voxel budget:",
        "Target screen size:",
        "Silhouette signature:",
        "Edge policy:",
        "Face value rule:",
        "Palette count:",
        "Mirror decision:",
        "Duplication decision:",
        "Target-size read:",
        "Rotation read:",
        "Grid + voxel budget:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
    "tests/character.md": [
        "Grid resolution:",
        "Voxel budget:",
        "Target screen size:",
        "Silhouette signature:",
        "Edge policy:",
        "Face value rule:",
        "Palette count:",
        "Mirror decision:",
        "Duplication decision:",
        "Target-size read:",
        "Rotation read:",
        "Grid + voxel budget:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
    "tests/structure.md": [
        "Grid resolution:",
        "Voxel budget:",
        "Target screen size:",
        "Silhouette signature:",
        "Edge policy:",
        "Face value rule:",
        "Palette count:",
        "Mirror decision:",
        "Duplication decision:",
        "Target-size read:",
        "Rotation read:",
        "Grid + voxel budget:",
        "Verification:",
        "Provenance: AI-assisted",
    ],
}

EVAL_FILES = [
    "tests/prop.md",
    "tests/character.md",
    "tests/structure.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,120}"
    r"(?:examples/|example\s+build|showcase\s+build|reference\s+screenshot)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"(?:examples/|example\s+build|showcase\s+build|reference\s+screenshot)"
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
    checker_path = root / "scripts" / "check_voxel_contract.py"
    if checker_path.is_file():
        checker = _load_module("check_voxel_contract", checker_path)

    scorer = None
    scorer_path = root / "scripts" / "score_voxel_audit.py"
    if scorer_path.is_file():
        scorer = _load_module("score_voxel_audit", scorer_path)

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
                errors.append(f"{md.relative_to(root)}:{lineno}: example build treated as a standard")

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*voxel-craft-contract\s*$", text, re.MULTILINE):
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
