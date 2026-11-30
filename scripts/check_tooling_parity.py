#!/usr/bin/env python3
"""Guard the intentionally duplicated per-skill tooling against silent drift.

Each skill package must stay self-contained (a skill is installed by copying
its own directory), so the lint/scorer scripts are copied into each skill
instead of importing a shared module. That duplication is deliberate, but it
drifts silently when one copy is edited. This script treats the copies as a
family and fails CI when one member changes shape or configuration.

Usage:
    python3 scripts/check_tooling_parity.py
"""

from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

EXPECTED_SCORER_COUNT = 3
EXPECTED_WEIGHTS = [0.4, 0.3, 0.3]
EXPECTED_OVERALL = 80
EXPECTED_MIN_LEVEL = 60
EXPECTED_VERIFIED = {"seen", "user-confirmed"}
SCORER_GLOBALS = ["LEVELS", "FIELD_PATTERNS", "EVIDENCE_PATTERNS"]

LINTER_GLOBALS = [
    "REQUIRED_FILES",
    "REQUIRED_TOKENS",
    "EVAL_FILES",
    "LINK_RE",
    "EXTERNAL_LINK_RE",
    "POSITIVE_USE_RE",
    "EXAMPLE_IS_STANDARD_RE",
]
LINTER_SHARED_PATTERNS = ["LINK_RE", "EXTERNAL_LINK_RE"]
LINTER_CORE_CHECKS = [
    "missing required file",
    "missing required concept",
    "broken link",
    "SKILL.md: missing frontmatter",
    "unexpected or missing skill name",
    "eval missing section",
    "definition of done has",
    "PASS:",
]
# The Tessel skill has no NEGATION_RE and uses different wording for its
# examples-as-standard check; both phrasings satisfy the shared invariant.
STANDARD_CHECK_VARIANTS = ("treated as a standard", "framed as a standard")
LINTER_REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "scripts/lint_skill.py",
]


def _normalized_dump(source: str) -> str:
    """Structural fingerprint: ignore every string literal, keep code shape."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            node.value = "<S>"
    return ast.dump(tree)


def _assignment(tree: ast.Module, name: str) -> ast.expr | None:
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(t, ast.Name) and t.id == name for t in targets):
                return node.value
    return None


def _literal(node: ast.expr | None):
    if node is None:
        return None
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError):
        return None


def _compiled_pattern(tree: ast.Module, name: str) -> str | None:
    node = _assignment(tree, name)
    if not isinstance(node, ast.Call):
        return None
    if not node.args:
        return None
    return _literal(node.args[0])


def _scorer_errors() -> list[str]:
    errors: list[str] = []
    paths = sorted(SKILLS.glob("*/scripts/score*.py"))
    if len(paths) != EXPECTED_SCORER_COUNT:
        errors.append(
            f"expected {EXPECTED_SCORER_COUNT} audit scorers, found {len(paths)}"
        )

    shapes: dict[str, list[str]] = {}
    for path in paths:
        rel = path.relative_to(ROOT)
        source = path.read_text(encoding="utf-8")
        shapes.setdefault(_normalized_dump(source), []).append(str(rel))

        tree = ast.parse(source)
        missing_globals = [name for name in SCORER_GLOBALS if _assignment(tree, name) is None]
        if missing_globals:
            errors.append(f"{rel}: missing shared definitions {missing_globals}")
        levels = _literal(_assignment(tree, "LEVELS"))
        if not isinstance(levels, list) or len(levels) != len(EXPECTED_WEIGHTS):
            errors.append(f"{rel}: LEVELS must have {len(EXPECTED_WEIGHTS)} entries")
        else:
            weights = [float(weight) for _, weight in levels]
            if weights != EXPECTED_WEIGHTS:
                errors.append(f"{rel}: weights {weights} != {EXPECTED_WEIGHTS}")

        overall = _literal(_assignment(tree, "PASS_OVERALL"))
        minimum = _literal(_assignment(tree, "MIN_LEVEL"))
        verified = _literal(_assignment(tree, "VERIFIED"))
        if overall != EXPECTED_OVERALL:
            errors.append(f"{rel}: PASS_OVERALL must be {EXPECTED_OVERALL}")
        if minimum != EXPECTED_MIN_LEVEL:
            errors.append(f"{rel}: MIN_LEVEL must be {EXPECTED_MIN_LEVEL}")
        if not isinstance(verified, set) or set(verified) != EXPECTED_VERIFIED:
            errors.append(f"{rel}: VERIFIED must be {sorted(EXPECTED_VERIFIED)}")

    if len(shapes) > 1:
        for rels in shapes.values():
            errors.append(f"scorer structure drift: {', '.join(sorted(rels))}")

    return errors


def _linter_errors() -> list[str]:
    errors: list[str] = []
    paths = sorted(SKILLS.glob("*/scripts/lint_skill.py"))
    if len(paths) != len(list(p for p in SKILLS.iterdir() if p.is_dir())):
        errors.append("not every skill ships a scripts/lint_skill.py")

    patterns: dict[str, dict[str, str | None]] = {}
    for path in paths:
        rel = path.relative_to(ROOT)
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)

        missing = [name for name in LINTER_GLOBALS if _assignment(tree, name) is None]
        if missing:
            errors.append(f"{rel}: missing shared definitions {missing}")
        if not any(isinstance(n, ast.FunctionDef) and n.name == "main" for n in tree.body):
            errors.append(f"{rel}: missing main()")

        for check in LINTER_CORE_CHECKS:
            if check not in source:
                errors.append(f"{rel}: missing core check {check!r}")
        if not any(variant in source for variant in STANDARD_CHECK_VARIANTS):
            errors.append(f"{rel}: missing examples-as-standard check")

        required = _literal(_assignment(tree, "REQUIRED_FILES"))
        if isinstance(required, list):
            for expected in LINTER_REQUIRED_FILES:
                if expected not in required:
                    errors.append(f"{rel}: REQUIRED_FILES missing {expected!r}")
        eval_files = _literal(_assignment(tree, "EVAL_FILES"))
        if not isinstance(eval_files, list) or not eval_files:
            errors.append(f"{rel}: EVAL_FILES must list at least one eval")

        patterns[str(rel.parent.parent.name)] = {
            name: _compiled_pattern(tree, name) for name in LINTER_SHARED_PATTERNS
        }

    for name in LINTER_SHARED_PATTERNS:
        values = {skill: data[name] for skill, data in patterns.items()}
        distinct = {repr(value) for value in values.values()}
        if len(distinct) > 1:
            errors.append(f"linter {name} drift across skills: {values}")

    return errors


def main() -> int:
    errors = _scorer_errors() + _linter_errors()
    if errors:
        print("FAIL: per-skill tooling parity")
        for error in errors:
            print(f"- {error}")
        return 1
    n_scorers = len(list(SKILLS.glob("*/scripts/score*.py")))
    n_linters = len(list(SKILLS.glob("*/scripts/lint_skill.py")))
    print(f"PASS: {n_scorers} scorers structurally identical, {n_linters} linters share core checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
