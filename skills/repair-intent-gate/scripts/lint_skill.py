#!/usr/bin/env python3
"""Lint the repair-intent-gate skill package.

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
    "references/intent-classification.md",
    "references/camera-and-face-identity.md",
    "references/repair-tells.md",
    "tests/README.md",
    "tests/building-facade.md",
    "tests/texture-polish.md",
    "tests/character-orientation.md",
    "scripts/check_repair_intent.py",
    "scripts/lint_skill.py",
]

REQUIRED_TOKENS = {
    "SKILL.md": [
        "name: repair-intent-gate",
        "rotate is not polish",
        "surface/finish",
        "form/scale",
        "orientation",
        "composition",
        "Intent mirror",
        "Assumption basis",
        "Intent confidence",
        "Intent confirmation",
        "0-40",
        "41-70",
        "71-89",
        "90-100",
        "invented",
        "Hero view",
        "Front face id",
        "Backface policy",
        "Assertion",
        "tools/list",
        "check_repair_intent.py",
        "AI-assisted",
    ],
    "README.md": [
        "rotate is not polish",
        "Intent mirror",
        "0-100",
        "Assumption basis",
        "check_repair_intent.py",
        "building-facade.md",
        "texture-polish.md",
        "character-orientation.md",
    ],
    "agents/openai.yaml": [
        "allow_implicit_invocation: true",
        "Intent mirror",
        "Do not rotate to polish",
        "AI-assisted",
    ],
    "references/intent-classification.md": [
        "Intent Classification",
        "Wording to class",
        "Forbidden-operation check",
        "Rule of thumb",
    ],
    "references/camera-and-face-identity.md": [
        "Camera and Face Identity",
        "Hero view contract",
        "Face identity map",
        "Backface policy",
    ],
    "references/repair-tells.md": [
        "Repair Tells",
        "Transform-as-polish",
        "Duplicate-as-scale",
        "Rule of thumb",
    ],
    "tests/README.md": [
        "Eval Set",
        "Intent mirror",
        "building-facade.md",
        "check_repair_intent.py",
    ],
    "tests/building-facade.md": [
        "Request class: surface/finish",
        "Hero view:",
        "Front face id:",
        "Backface policy:",
        "Intent mirror:",
        "Assumption basis:",
        "Intent confidence:",
        "Intent confirmation:",
        "Planned operations:",
        "Assertion:",
        "Provenance: AI-assisted",
    ],
    "tests/texture-polish.md": [
        "Request class: surface/finish",
        "Hero view:",
        "Front face id:",
        "Planned operations:",
        "Intent mirror:",
        "Assumption basis:",
        "Intent confidence:",
        "Intent confirmation:",
        "Assertion:",
        "Provenance: AI-assisted",
    ],
    "tests/character-orientation.md": [
        "Request class: orientation",
        "Hero view:",
        "Front face id:",
        "Planned operations:",
        "Intent mirror:",
        "Assumption basis:",
        "Intent confidence:",
        "Intent confirmation:",
        "Assertion:",
        "Provenance: AI-assisted",
    ],
}

EVAL_FILES = [
    "tests/building-facade.md",
    "tests/texture-polish.md",
    "tests/character-orientation.md",
]

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
POSITIVE_USE_RE = re.compile(
    r"\b(?:use|using|follow|match|copy|benchmark|calibrate|treat)\b"
    r"[^.\n]{0,120}"
    r"(?:examples/|example\s+asset|showcase\s+model|showcase\s+asset)"
    r"[^.\n]{0,60}\b(?:as|for)\b"
    r"[^.\n]{0,30}\b(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
EXAMPLE_IS_STANDARD_RE = re.compile(
    r"(?:examples/|example\s+asset|showcase\s+model|showcase\s+asset)"
    r"[^.\n]{0,80}\b(?:is|are)\b\s+(?:the\s+)?"
    r"(?:standard|reference|benchmark|calibration|quality\s+bar)\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"\b(?:not|never|no|do\s+not|avoid|forbidden)\b",
    re.IGNORECASE,
)


def main() -> int:
    root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
    errors: list[str] = []

    checker = None
    checker_path = root / "scripts" / "check_repair_intent.py"
    if checker_path.is_file():
        spec = importlib.util.spec_from_file_location("check_repair_intent", checker_path)
        if spec is not None and spec.loader is not None:
            checker = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(checker)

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
                errors.append(f"{md.relative_to(root)}:{lineno}: example asset treated as a standard")

    skill = root / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md: missing frontmatter")
        if not re.search(r"^name:\s*repair-intent-gate\s*$", text, re.MULTILINE):
            errors.append("SKILL.md: unexpected or missing skill name")
        if "Definition of done" in text:
            done_section = text.split("## Definition of done", 1)[1].split("\n## ", 1)[0]
            count = len(re.findall(r"^\d+\.\s", done_section, re.MULTILINE))
            if count != 10:
                errors.append(f"SKILL.md: definition of done has {count} items, expected 10")

    for rel in EVAL_FILES:
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for heading in ("Request", "Classification", "Camera frame", "Intent mirror", "Repair plan", "Audit"):
            if heading.lower() not in lowered:
                errors.append(f"{rel}: eval missing section {heading!r}")
        if "done check" not in lowered and "definition of done" not in lowered:
            errors.append(f"{rel}: eval missing done check")
        if checker is not None:
            for error in checker.validate_plan(text):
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
