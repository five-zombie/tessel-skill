"""Unit tests for the repo-level metadata and tooling-parity guards."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import pathlib
import shutil
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_guard(filename: str):
    path = ROOT / "scripts" / filename
    spec = importlib.util.spec_from_file_location(filename.replace("-", "_"), path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(module) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = module.main()
    return code, out.getvalue()


class MetadataGuardTests(unittest.TestCase):
    def test_repository_passes(self) -> None:
        code, output = run(load_guard("check_metadata.py"))
        self.assertEqual(0, code, output)

    def _fixture(self, module, root: pathlib.Path) -> None:
        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        (root / "package.json").write_text(json.dumps(package), encoding="utf-8")
        (root / "plugin.json").write_text(json.dumps(plugin), encoding="utf-8")
        (root / "README.md").write_text(
            "# Tessel Skill\n/tessel-skill:demo\nfive-zombie/tessel-skill\n"
            + "\n".join(p.name for p in (ROOT / "skills").iterdir() if p.is_dir()),
            encoding="utf-8",
        )
        (root / "LICENSE").write_text(
            f"MIT License\n\nCopyright (c) 2026 {module.CANONICAL_AUTHOR}\n",
            encoding="utf-8",
        )
        skills = root / "skills"
        for skill_dir in (ROOT / "skills").iterdir():
            if not skill_dir.is_dir():
                continue
            dest = skills / skill_dir.name
            (dest / "scripts").mkdir(parents=True)
            (dest / "agents").mkdir(parents=True)
            for rel in ("SKILL.md", "agents/openai.yaml"):
                shutil.copy(skill_dir / rel, dest / rel)
            shutil.copy(skill_dir / "scripts" / "lint_skill.py", dest / "scripts" / "lint_skill.py")

    def test_version_mismatch_is_rejected(self) -> None:
        module = load_guard("check_metadata.py")
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._fixture(module, root)
            plugin_path = root / "plugin.json"
            plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
            plugin["version"] = "9.9.9"
            plugin_path.write_text(json.dumps(plugin), encoding="utf-8")

            module.ROOT = root
            code, output = run(module)
            self.assertEqual(1, code)
            self.assertIn("version mismatch", output)

    def test_non_english_token_is_rejected(self) -> None:
        module = load_guard("check_metadata.py")
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._fixture(module, root)
            skill_md = next((root / "skills").glob("*/SKILL.md"))
            skill_md.write_text(
                skill_md.read_text(encoding="utf-8") + "\nMantra: contoh example.\n",
                encoding="utf-8",
            )

            module.ROOT = root
            code, output = run(module)
            self.assertEqual(1, code)
            self.assertIn("non-English token 'contoh'", output)


class ToolingParityGuardTests(unittest.TestCase):
    def _fixture(self, root: pathlib.Path) -> None:
        skills = root / "skills"
        for skill_dir in (ROOT / "skills").iterdir():
            if not skill_dir.is_dir():
                continue
            dest = skills / skill_dir.name / "scripts"
            dest.mkdir(parents=True)
            for source in skill_dir.glob("scripts/score*.py"):
                shutil.copy(source, dest / source.name)
            linter = skill_dir / "scripts" / "lint_skill.py"
            if linter.is_file():
                shutil.copy(linter, dest / "lint_skill.py")

    def test_repository_passes(self) -> None:
        code, output = run(load_guard("check_tooling_parity.py"))
        self.assertEqual(0, code, output)

    def test_scorer_drift_is_rejected(self) -> None:
        module = load_guard("check_tooling_parity.py")
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._fixture(root)
            module.ROOT = root
            module.SKILLS = root / "skills"
            scorer = next((root / "skills").glob("*/scripts/score*.py"))
            scorer.write_text(
                scorer.read_text(encoding="utf-8") + "\nEXTRA_DRIFT = 1\n",
                encoding="utf-8",
            )
            code, output = run(module)
            self.assertEqual(1, code)
            self.assertIn("scorer structure drift", output)

    def test_linter_drift_is_rejected(self) -> None:
        module = load_guard("check_tooling_parity.py")
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._fixture(root)
            module.ROOT = root
            module.SKILLS = root / "skills"
            linter = next((root / "skills").glob("*/scripts/lint_skill.py"))
            linter.write_text(
                linter.read_text(encoding="utf-8").replace("broken link", "bad link"),
                encoding="utf-8",
            )
            code, output = run(module)
            self.assertEqual(1, code)
            self.assertIn("missing core check 'broken link'", output)


if __name__ == "__main__":
    unittest.main()
