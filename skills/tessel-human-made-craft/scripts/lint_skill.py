#!/usr/bin/env python3
"""Lint the tessel-human-made-craft skill package.

Usage:
    python3 scripts/lint_skill.py [skill_root]

Checks structure, relative links, required concepts, eval coverage, and that no
file tells the agent to treat bundled examples or sky examples as a standard.
"""

from __future__ import annotations

import pathlib
import re
import sys

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "references/ai-failure-modes.md",
    "references/craft-contract.md",
    "references/mcp-tool-playbook.md",
    "references/sky-assets.md",
    "references/visual-ai-tells.md",
    "references/artifact-audit.md",
    "references/stop-condition-templates.md",
    "tests/README.md",
    "tests/brief-to-contract.md",
    "tests/pixel-sprite.md",
    "tests/lowpoly-prop.md",
    "tests/character.md",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: tessel-human-made-craft",
        "tools/list",
        "Assumptions",
        "Source of truth",
        "Mirror decision",
        "Duplication decision",
        "Stop conditions",
        "Definition of done",
        "human-made-feel",
        "sky example assets are never the standard",
        "purely human-authored",
        "smallest sufficient tool set",
        "stop-condition-templates.md",
    ],
    "README.md": [
        "sky example assets are never the standard",
        "lint_skill.py",
        "brief-to-contract.md",
        "pixel-sprite.md",
        "lowpoly-prop.md",
        "character.md",
        "stop-condition-templates.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "tools/list",
        "sky showcase assets are not standards",
    ],
    "references/ai-failure-modes.md": [
        "Duplication",
        "Mirroring",
        "Wrong medium grammar",
        "Reference-as-standard drift",
        "Source-of-truth contradiction",
        "sky-assets.md",
    ],
    "references/craft-contract.md": [
        "Assumptions",
        "Source of truth",
        "Mirror decision",
        "Duplication decision",
        "References",
        "Provenance",
        "session-local",
    ],
    "references/mcp-tool-playbook.md": [
        "tools/list",
        "smallest sufficient tool set",
        "Sky texture / skydome",
        "version drift",
    ],
    "references/sky-assets.md": [
        "light field",
        "Sky example assets are never the standard",
        "Mirror and duplication decisions for sky",
        "Sky audit add-on",
        "AI-assisted",
    ],
    "references/visual-ai-tells.md": [
        "Sky and atmosphere",
        "Workflow-level tells",
        "sky example assets are never the standard",
    ],
    "references/artifact-audit.md": [
        "Source of truth",
        "Definition of done",
        "sky-assets.md",
    ],
    "references/stop-condition-templates.md": [
        "Stop-Condition Templates",
        "Sky example assets are never the standard",
        "Cannot visually inspect the render",
        "living artist",
        "scope: session-only",
    ],
    "tests/README.md": [
        "Eval Set",
        "lint_skill.py",
        "Sky example assets are never the standard",
    ],
    "tests/brief-to-contract.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no Tessel `examples/` asset",
        "no showcase sky asset",
    ],
    "tests/pixel-sprite.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no Tessel `examples/` asset",
    ],
    "tests/lowpoly-prop.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no Tessel `examples/` asset",
    ],
    "tests/character.md": [
        "tools/list",
        "Mirror decision",
        "Duplication decision",
        "Audit",
        "Provenance",
        "no Tessel `examples/` asset",
    ],
}

EVAL_FILES = [
    "tests/brief-to-contract.md",
    "tests/pixel-sprite.md",
    "tests/lowpoly-prop.md",
    "tests/character.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,100}"
    r"\b(?:bundled\s+)?(?:examples/|sky\s+example|showcase\s+sky)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"\b(?:examples/|sky\s+example|showcase\s+sky)"
    r"[^.\n]{0,80}\b(?:is|are)\b\s+(?:the\s+)?"
    r"(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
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
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"{md.relative_to(root)}: broken link {target!r}")
        for lineno, line in enumerate(text.splitlines(), 1):
            if POSITIVE_USE_RE.search(line) or EXAMPLE_IS_STANDARD_RE.search(line):
                errors.append(
                    f"{md.relative_to(root)}:{lineno}: example/sky asset framed as a standard"
                )

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*tessel-human-made-craft\s*$", text, re.MULTILINE):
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
