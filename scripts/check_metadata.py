#!/usr/bin/env python3
"""Validate repository metadata and the documented skill inventory.

Covers the gaps left by the generic per-skill validator: canonical naming,
version sync between the npm package and the plugin manifest, README coverage
of every shipped skill, and required skill entry points.

Usage:
    python3 scripts/check_metadata.py
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CANONICAL_NAME = "tessel-skill"


def main() -> int:
    errors: list[str] = []

    package_path = ROOT / "package.json"
    plugin_path = ROOT / "plugin.json"
    readme_path = ROOT / "README.md"
    for path in (package_path, plugin_path, readme_path):
        if not path.is_file():
            errors.append(f"missing {path.relative_to(ROOT)}")

    if not errors:
        package = json.loads(package_path.read_text(encoding="utf-8"))
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        readme = readme_path.read_text(encoding="utf-8")

        if package.get("name") != CANONICAL_NAME:
            errors.append(
                f"package.json name {package.get('name')!r} != {CANONICAL_NAME!r}"
            )
        if plugin.get("name") != CANONICAL_NAME:
            errors.append(
                f"plugin.json name {plugin.get('name')!r} != {CANONICAL_NAME!r}"
            )
        if plugin.get("version") != package.get("version"):
            errors.append(
                f"version mismatch: package {package.get('version')!r}, "
                f"plugin {plugin.get('version')!r}"
            )
        if not package.get("license"):
            errors.append("package.json: missing license")
        if "skills" not in package.get("files", []):
            errors.append("package.json: files must include 'skills'")
        if not package.get("description"):
            errors.append("package.json: missing description")
        if not package.get("repository"):
            errors.append("package.json: missing repository")
        schema = str(plugin.get("$schema", ""))
        if not schema.startswith("https://"):
            errors.append("plugin.json: $schema must be an https URL")
        if not plugin.get("description"):
            errors.append("plugin.json: missing description")
        if f"/{CANONICAL_NAME}:" not in readme:
            errors.append(f"README.md: plugin namespace /{CANONICAL_NAME}: is not documented")

        skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        if not skill_dirs:
            errors.append("no skill directories found")
        for skill_dir in skill_dirs:
            if skill_dir.name not in readme:
                errors.append(f"README.md: skill {skill_dir.name!r} is not listed")
            for rel in ("SKILL.md", "agents/openai.yaml", "scripts/lint_skill.py"):
                if not (skill_dir / rel).is_file():
                    errors.append(f"{skill_dir.name}: missing {rel}")

    if errors:
        print("FAIL: repository metadata")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: canonical name {CANONICAL_NAME}, metadata synced, {len(skill_dirs)} skills documented")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
