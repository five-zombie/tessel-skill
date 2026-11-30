"""Unit tests for the prose-only skill linters.

The texture and Tessel craft skills have no contract/score gate; their
lint_skill.py is their only automated regression check. These tests exercise
it directly instead of relying only on the CI smoke run.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = ("tessel-human-made-craft", "texture-intent-contract")


def load_linter(name: str):
    path = ROOT / "skills" / name / "scripts" / "lint_skill.py"
    spec = importlib.util.spec_from_file_location(f"lint_{name.replace('-', '_')}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_linter(module, argv: list[str]) -> tuple[int, str]:
    out = io.StringIO()
    with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
        code = module.main()
    return code, out.getvalue()


class ProseSkillLinterTests(unittest.TestCase):
    def test_shipped_skills_pass(self) -> None:
        for name in SKILLS:
            code, output = run_linter(load_linter(name), ["lint_skill.py"])
            self.assertEqual(0, code, f"{name}: {output}")

    def test_missing_skill_md_is_rejected(self) -> None:
        for name in SKILLS:
            with tempfile.TemporaryDirectory() as tmp:
                skill_dir = pathlib.Path(tmp) / name
                (skill_dir / "agents").mkdir(parents=True)
                (skill_dir / "agents" / "openai.yaml").write_text(
                    "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
                )
                code, output = run_linter(load_linter(name), ["lint_skill.py", str(skill_dir)])
                self.assertEqual(1, code)
                self.assertIn("missing required file: SKILL.md", output)

    def test_broken_link_is_reported(self) -> None:
        for name in SKILLS:
            with tempfile.TemporaryDirectory() as tmp:
                skill_dir = pathlib.Path(tmp) / name
                (skill_dir / "agents").mkdir(parents=True)
                (skill_dir / "agents" / "openai.yaml").write_text(
                    "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
                )
                (skill_dir / "SKILL.md").write_text(
                    f"---\nname: {name}\ndescription: Test skill.\nmetadata:\n"
                    "  short-description: Test\n---\n\n[missing](references/nope.md)\n",
                    encoding="utf-8",
                )
                code, output = run_linter(load_linter(name), ["lint_skill.py", str(skill_dir)])
                self.assertEqual(1, code)
                self.assertIn("broken link", output)


if __name__ == "__main__":
    unittest.main()
