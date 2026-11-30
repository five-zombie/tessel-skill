#!/usr/bin/env python3
"""Lint the texture-intent-contract skill package.

Usage:
    python3 scripts/lint_skill.py [skill_root]

Checks structure, relative links, required concepts, eval coverage, Trigger/Then
pairs, and that no file treats contoh texture or example textures as a standard.
"""

from __future__ import annotations

import pathlib
import re
import sys

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "references/material-logic.md",
    "references/scale-and-tiling.md",
    "references/light-response.md",
    "references/texture-tells.md",
    "references/texture-audit.md",
    "references/stop-condition-templates.md",
    "references/tessel-module.md",
    "tests/README.md",
    "tests/metal-prop.md",
    "tests/cloth-character.md",
    "tests/stone-tile-set.md",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: texture-intent-contract",
        "tools/list",
        "Assumptions",
        "Source of truth",
        "Mirror decision",
        "Duplication decision",
        "Definition of done",
        "human-made-feel",
        "contoh texture ngak boleh jadi standard",
        "smallest sufficient tool set",
        "capture",
        "craft",
        "procedural",
        "three distances",
    ],
    "README.md": [
        "contoh texture ngak boleh jadi standard",
        "lint_skill.py",
        "metal-prop.md",
        "cloth-character.md",
        "stone-tile-set.md",
        "stop-condition-templates.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "verify tool schemas",
        "contoh texture",
    ],
    "references/material-logic.md": [
        "Substrate",
        "Process",
        "History",
        "capture",
        "craft",
        "procedural",
        "Hard failures",
    ],
    "references/scale-and-tiling.md": [
        "units per texel",
        "Repeat budget",
        "Seam discipline",
        "Procedural permission test",
    ],
    "references/light-response.md": [
        "Albedo",
        "Roughness",
        "Normal",
        "Emissive",
        "No baked light",
    ],
    "references/texture-tells.md": [
        "Texture Tells",
        "Rule of thumb",
        "contoh texture",
    ],
    "references/texture-audit.md": [
        "Three distances",
        "Region matrix re-check",
        "Definition of done",
    ],
    "references/stop-condition-templates.md": [
        "Stop-Condition Templates",
        "Contoh texture ngak boleh jadi standard",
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
        "Contoh texture ngak boleh jadi standard",
    ],
    "tests/metal-prop.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no example texture",
    ],
    "tests/cloth-character.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no example texture",
    ],
    "tests/stone-tile-set.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no example texture",
    ],
}

EVAL_FILES = [
    "tests/metal-prop.md",
    "tests/cloth-character.md",
    "tests/stone-tile-set.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,120}"
    r"(?:examples/|example\s+texture|contoh\s+texture|showcase\s+texture)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"(?:examples/|example\s+texture|contoh\s+texture|showcase\s+texture)"
    r"[^.\n]{0,80}\b(?:is|are)\b\s+(?:the\s+)?"
    r"(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"\b(?:not|never|no|do\s+not|avoid|forbidden|ngak\s+boleh)\b",
    re.IGNORECASE,
)


def main() -> int:
    root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"missing required file: {rel}")

    for rel, tokens in REQUIRED_TOKENS.items():
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for token in tokens:
            if token.lower() not in lowered:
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
                    f"{md.relative_to(root)}:{lineno}: contoh texture/example treated as a standard"
                )

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*texture-intent-contract\s*$", text, re.MULTILINE):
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
        for heading in ("Brief", "Step 0", "Craft contract", "Tool pass", "Audit"):
            if heading.lower() not in text.lower():
                errors.append(f"{rel}: eval missing section {heading!r}")
        lowered_text = text.lower()
        if "done check" not in lowered_text and "definition of done" not in lowered_text:
            errors.append(f"{rel}: eval missing done check")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(REQUIRED_FILES)} required files, {len(EVAL_FILES)} evals, links and concepts OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
