"""Unit tests for the repair intent gate."""

from __future__ import annotations

import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKER_PATH = ROOT / "skills" / "repair-intent-gate" / "scripts" / "check_repair_intent.py"

spec = importlib.util.spec_from_file_location("check_repair_intent", CHECKER_PATH)
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

VALID_PLAN = """Request class: surface/finish
Hero view: front camera looking along +Z
Front face id: main facade F-front
Visible faces from hero: front, side-left
Backface policy: hidden
Invariant: both volumes present a front facade to the hero view
Intent mirror: You want: the volumes to read as one from the front | Seen from: locked front camera | I will change: facade, transition, material | I will not change: rotate, mirror, scale, duplicate | Success means: the hero view sees front facades only
Assumption basis: from brief
Intent confidence: 92
Intent confirmation: confirmed
Planned operations: facade, transition, material
Assertion: after the repair, the hero view sees the front facade of both volumes
Provenance: AI-assisted
"""


class RepairGateTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("building-facade.md", "texture-polish.md", "character-orientation.md"):
            path = ROOT / "skills" / "repair-intent-gate" / "tests" / name
            self.assertEqual([], checker.validate_plan(path.read_text(encoding="utf-8")), name)

    def test_valid_plan_passes(self) -> None:
        self.assertEqual([], checker.validate_plan(VALID_PLAN))

    def test_rotate_in_surface_finish_fails(self) -> None:
        text = VALID_PLAN.replace("facade, transition, material", "facade, rotate, material")
        self.assertTrue(any("forbids operation" in e for e in checker.validate_plan(text)))

    def test_duplicate_in_form_scale_fails(self) -> None:
        text = VALID_PLAN.replace("Request class: surface/finish", "Request class: form/scale")
        text = text.replace("facade, transition, material", "volume, duplicate")
        self.assertTrue(any("forbids operation" in e for e in checker.validate_plan(text)))

    def test_orientation_rotation_passes(self) -> None:
        text = VALID_PLAN.replace("Request class: surface/finish", "Request class: orientation")
        text = text.replace("facade, transition, material", "rotate")
        self.assertEqual([], checker.validate_plan(text))

    def test_missing_hero_view_fails(self) -> None:
        text = VALID_PLAN.replace("Hero view: front camera looking along +Z", "Camera: front")
        self.assertTrue(any("hero view" in e for e in checker.validate_plan(text)))

    def test_low_pending_confidence_fails(self) -> None:
        text = VALID_PLAN.replace("Intent confidence: 92", "Intent confidence: 60")
        text = text.replace("Intent confirmation: confirmed", "Intent confirmation: pending")
        self.assertTrue(any("below 71" in e for e in checker.validate_plan(text)))

    def test_confirmed_below_90_fails(self) -> None:
        text = VALID_PLAN.replace("Intent confidence: 92", "Intent confidence: 80")
        self.assertTrue(any("at least 90" in e for e in checker.validate_plan(text)))

    def test_pending_at_90_fails(self) -> None:
        text = VALID_PLAN.replace("Intent confirmation: confirmed", "Intent confirmation: pending")
        self.assertTrue(any("requires intent confirmation" in e for e in checker.validate_plan(text)))

    def test_invented_assumption_fails(self) -> None:
        text = VALID_PLAN.replace("Assumption basis: from brief", "Assumption basis: invented")
        self.assertTrue(any("invented" in e for e in checker.validate_plan(text)))

    def test_corrected_confirmation_fails(self) -> None:
        text = VALID_PLAN.replace("Intent confirmation: confirmed", "Intent confirmation: corrected")
        self.assertTrue(any("'corrected' requires" in e for e in checker.validate_plan(text)))

    def test_incomplete_mirror_fails(self) -> None:
        text = VALID_PLAN.replace("I will not change: rotate, mirror, scale, duplicate | ", "")
        self.assertTrue(any("intent mirror missing part" in e for e in checker.validate_plan(text)))


if __name__ == "__main__":
    unittest.main()
