"""Unit tests for the generic skill-package validator."""

from __future__ import annotations

import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "scripts" / "validate-skill-package.py"

spec = importlib.util.spec_from_file_location("validate_skill_package", VALIDATOR_PATH)
assert spec is not None and spec.loader is not None
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class SkillPackageTests(unittest.TestCase):
    def test_shipped_skills_are_valid(self) -> None:
        skills = sorted((ROOT / "skills").iterdir())
        self.assertTrue(skills, "expected at least one skill")
        for skill_dir in skills:
            if skill_dir.is_dir():
                self.assertEqual([], validator.validate_skill(skill_dir), skill_dir.name)

    def test_missing_skill_md_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = pathlib.Path(tmp) / "example-skill"
            skill_dir.mkdir()
            errors = validator.validate_skill(skill_dir)
            self.assertTrue(any("missing SKILL.md" in error for error in errors))

    def test_name_must_match_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = pathlib.Path(tmp) / "example-skill"
            (skill_dir / "agents").mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "---\nname: wrong-name\ndescription: Test skill.\nmetadata:\n"
                "  short-description: Test\n---\n\n# Test\n",
                encoding="utf-8",
            )
            (skill_dir / "agents" / "openai.yaml").write_text(
                "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
            )
            errors = validator.validate_skill(skill_dir)
            self.assertTrue(any("does not match directory" in error for error in errors))

    def test_broken_link_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = pathlib.Path(tmp) / "example-skill"
            (skill_dir / "agents").mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "---\nname: example-skill\ndescription: Test skill.\nmetadata:\n"
                "  short-description: Test\n---\n\n[missing](references/nope.md)\n",
                encoding="utf-8",
            )
            (skill_dir / "agents" / "openai.yaml").write_text(
                "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
            )
            errors = validator.validate_skill(skill_dir)
            self.assertTrue(any("broken link" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
