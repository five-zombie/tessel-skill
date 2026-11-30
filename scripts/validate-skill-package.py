#!/usr/bin/env python3
"""Generic structure validator for one installable skill package.

Usage:
    python3 scripts/validate-skill-package.py skills/<skill-name>/
"""

from __future__ import annotations

import pathlib
import re
import sys

LINK_RE = re.compile(r"\]\(([^)]+)\)")
EXTERNAL_LINK_RE = re.compile(r"^(?:https?://|mailto:|#)")
FRONTMATTER_NAME_RE = re.compile(r"^name:\s*(\S+)\s*$", re.MULTILINE)


def validate_skill(skill_dir: pathlib.Path) -> list[str]:
    """Return a list of problems found in one skill directory."""
    errors: list[str] = []
    skill_dir = pathlib.Path(skill_dir).resolve()

    if not skill_dir.is_dir():
        return [f"not a directory: {skill_dir}"]

    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"missing SKILL.md: {skill_dir}"]

    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md: missing frontmatter")
    else:
        parts = text.split("---\n", 2)
        if len(parts) < 3:
            errors.append("SKILL.md: unclosed frontmatter")
        else:
            frontmatter = parts[1]
            name_match = FRONTMATTER_NAME_RE.search(frontmatter)
            if not name_match:
                errors.append("SKILL.md: missing frontmatter name")
            elif name_match.group(1) != skill_dir.name:
                errors.append(
                    f"SKILL.md: name {name_match.group(1)!r} does not match directory {skill_dir.name!r}"
                )
            if not re.search(r"^description:\s*\S", frontmatter, re.MULTILINE):
                errors.append("SKILL.md: missing or empty description")
            if not re.search(r"^metadata:\s*$", frontmatter, re.MULTILINE):
                errors.append("SKILL.md: missing metadata block")
            elif not re.search(r"^\s+short-description:\s*\S", frontmatter, re.MULTILINE):
                errors.append("SKILL.md: missing metadata.short-description")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.is_file():
        errors.append("missing agents/openai.yaml")
    elif "allow_implicit_invocation: true" not in openai_yaml.read_text(encoding="utf-8"):
        errors.append("agents/openai.yaml: missing allow_implicit_invocation: true")

    for md in sorted(skill_dir.rglob("*.md")):
        content = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
            clean = target.strip()
            if EXTERNAL_LINK_RE.match(clean):
                continue
            if clean.startswith(".."):
                errors.append(f"{md.relative_to(skill_dir)}: link escapes skill package: {target!r}")
                continue
            path_part = clean.split("#", 1)[0].strip()
            if not path_part:
                continue
            if not (md.parent / path_part).resolve().exists():
                errors.append(f"{md.relative_to(skill_dir)}: broken link {target!r}")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 validate-skill-package.py <skill-dir>", file=sys.stderr)
        return 2

    skill_dir = pathlib.Path(sys.argv[1])
    errors = validate_skill(skill_dir)
    if errors:
        print(f"FAIL: {skill_dir}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
