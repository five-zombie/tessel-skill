#!/usr/bin/env python3
"""Lint the low-mid-poly-craft skill package.

Usage:
    python3 scripts/lint_skill.py [skill_root]

Checks structure, relative links, required concepts, eval coverage, Trigger/Then
pairs, contract gates, audit score gates, and that no file treats contoh
low-poly or example meshes as a standard.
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
    "references/perceived-density.md",
    "references/silhouette-and-proportion.md",
    "references/facet-and-edge-strategy.md",
    "references/edge-map-template.md",
    "references/joint-patterns.md",
    "references/topology-budget.md",
    "references/material-and-shading.md",
    "references/platform-and-lod.md",
    "references/lowpoly-tells.md",
    "references/lowpoly-audit.md",
    "references/audit-scorecard.md",
    "references/repair-playbook.md",
    "references/stop-condition-templates.md",
    "references/tessel-module.md",
    "tests/README.md",
    "tests/camera-prop.md",
    "tests/character-bust.md",
    "tests/stone-arch.md",
    "scripts/check_contract.py",
    "scripts/score_audit.py",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: low-mid-poly-craft",
        "tools/list",
        "Assumptions",
        "Source of truth",
        "Mirror decision",
        "Duplication decision",
        "Definition of done",
        "human-made-feel",
        "contoh low-poly ngak boleh jadi standard",
        "smallest sufficient tool set",
        "check_contract.py",
        "score_audit.py",
        "Companion routing",
        "joint-patterns.md",
        "platform-and-lod.md",
        "audit-scorecard.md",
        "budget",
        "turntable",
        "hard",
        "smooth",
    ],
    "README.md": [
        "contoh low-poly ngak boleh jadi standard",
        "lint_skill.py",
        "camera-prop.md",
        "character-bust.md",
        "stone-arch.md",
        "check_contract.py",
        "score_audit.py",
        "edge-map-template.md",
        "joint-patterns.md",
        "platform-and-lod.md",
        "audit-scorecard.md",
        "repair-playbook.md",
        "stop-condition-templates.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "budget",
        "contoh low-poly",
    ],
    "references/perceived-density.md": [
        "Perceived Density",
        "Budget allocation",
        "Screen size decides detail",
        "Do not spend on",
    ],
    "references/silhouette-and-proportion.md": [
        "Mass first",
        "Silhouette signature",
        "Grounding",
        "Authored asymmetry",
    ],
    "references/facet-and-edge-strategy.md": [
        "Facet hierarchy",
        "Planar regions",
        "Bevel discipline",
        "Hard vs smooth",
    ],
    "references/edge-map-template.md": [
        "Edge Map Template",
        "Required table",
        "Hard/smooth",
        "scripts/check_contract.py",
    ],
    "references/joint-patterns.md": [
        "Joint Patterns",
        "Quad path",
        "N-gon",
        "pole location",
        "Audit",
    ],
    "references/topology-budget.md": [
        "Region budget table",
        "Quads, triangles, poles, n-gons",
        "Deformation zones",
        "Repair order when over budget",
    ],
    "references/material-and-shading.md": [
        "Material count",
        "Vertex colors",
        "Normal strategy",
        "No texture rescue",
    ],
    "references/platform-and-lod.md": [
        "Platform and LOD",
        "Budget per LOD",
        "Silhouette survival",
        "UV seam and hard edge",
        "Audit gate",
    ],
    "references/lowpoly-tells.md": [
        "Low-Poly Tells",
        "Rule of thumb",
        "contoh low-poly",
    ],
    "references/lowpoly-audit.md": [
        "Three levels",
        "Scored audit",
        "score_audit.py",
        "Region re-check",
        "Definition of done",
    ],
    "references/audit-scorecard.md": [
        "Audit Scorecard",
        "Pass rule",
        "Level 1: target-size read",
        "Level 2: turntable read",
        "Level 3: topology + budget",
        "Repair routing",
    ],
    "references/repair-playbook.md": [
        "Repair Playbook",
        "Over budget",
        "Looks blobby",
        "After any repair",
    ],
    "references/stop-condition-templates.md": [
        "Stop-Condition Templates",
        "Contoh low-poly ngak boleh jadi standard",
        "Cannot visually inspect the render",
        "living artist",
        "scope: session-only",
    ],
    "references/tessel-module.md": [
        "tools/list",
        "smallest sufficient tool set",
        "Intent → tool mapping",
    ],
    "tests/README.md": [
        "Eval Set",
        "lint_skill.py",
        "Contoh low-poly ngak boleh jadi standard",
    ],
    "tests/camera-prop.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit score",
        "Target-size read:",
        "Turntable read:",
        "Topology + budget:",
        "Verification:",
        "Audit",
        "Provenance",
        "no contoh low-poly",
    ],
    "tests/character-bust.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit score",
        "Target-size read:",
        "Turntable read:",
        "Topology + budget:",
        "Verification:",
        "Audit",
        "Provenance",
        "no contoh low-poly",
    ],
    "tests/stone-arch.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit score",
        "Target-size read:",
        "Turntable read:",
        "Topology + budget:",
        "Verification:",
        "Audit",
        "Provenance",
        "no contoh low-poly",
    ],
}

EVAL_FILES = [
    "tests/camera-prop.md",
    "tests/character-bust.md",
    "tests/stone-arch.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,120}"
    r"(?:examples/|example\s+mesh|contoh\s+low-poly|showcase\s+mesh)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"(?:examples/|example\s+mesh|contoh\s+low-poly|showcase\s+mesh)"
    r"[^.\n]{0,80}\b(?:is|are)\b\s+(?:the\s+)?"
    r"(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"\b(?:not|never|no|do\s+not|avoid|forbidden|ngak\s+boleh)\b",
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
    checker_path = root / "scripts" / "check_contract.py"
    if checker_path.is_file():
        checker = _load_module("check_contract", checker_path)

    scorer = None
    scorer_path = root / "scripts" / "score_audit.py"
    if scorer_path.is_file():
        scorer = _load_module("score_audit", scorer_path)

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
                errors.append(
                    f"{md.relative_to(root)}:{lineno}: contoh low-poly/example mesh treated as a standard"
                )

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*low-mid-poly-craft\s*$", text, re.MULTILINE):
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
        for heading in ("Brief", "Step 0", "Craft contract", "Tool pass", "Audit", "Audit score"):
            if heading.lower() not in text.lower():
                errors.append(f"{rel}: eval missing section {heading!r}")
        lowered_text = text.lower()
        if "done check" not in lowered_text and "definition of done" not in lowered_text:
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
