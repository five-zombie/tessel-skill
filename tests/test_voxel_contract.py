"""Unit tests for the voxel art contract and audit gates."""

from __future__ import annotations

import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "voxel-craft-contract"


def _load(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker = _load("check_voxel_contract", SKILL / "scripts" / "check_voxel_contract.py")
scorer = _load("score_voxel_audit", SKILL / "scripts" / "score_voxel_audit.py")

VALID_CONTRACT = """Intent: Test prop.
Medium: voxel art
Grid resolution: 1
Voxel budget: 400
Target screen size: 80 px
Silhouette signature: a tower with an offset turret
Edge policy: stair-step
Face value rule: directional light
Palette count: 6
Mirror decision: turret on the left only
Duplication decision: stair runs by construction
Assumptions: light from upper left
Invariants: 1-unit grid, 400 voxels max
Edit authorization: new prop
Provenance: AI-assisted
"""

VALID_AUDIT = """## Audit score

Target-size read: 90
Target-size read evidence: silhouette reads at 160 px
Rotation read: 86
Rotation read evidence: chamfer holds at 180 degrees
Grid + voxel budget: 92
Grid + voxel budget evidence: 700 voxels within budget
Verification: seen
"""


class VoxelContractTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("prop.md", "character.md", "structure.md"):
            path = SKILL / "tests" / name
            self.assertEqual([], checker.validate_contract(path.read_text(encoding="utf-8")), name)

    def test_valid_contract_passes(self) -> None:
        self.assertEqual([], checker.validate_contract(VALID_CONTRACT))

    def test_missing_grid_resolution_fails(self) -> None:
        text = VALID_CONTRACT.replace("Grid resolution: 1", "Grid resolution: fine")
        self.assertTrue(any("grid resolution" in e for e in checker.validate_contract(text)))

    def test_bad_budget_fails(self) -> None:
        text = VALID_CONTRACT.replace("Voxel budget: 400", "Voxel budget: zero")
        self.assertTrue(any("voxel budget" in e for e in checker.validate_contract(text)))

    def test_bad_edge_policy_fails(self) -> None:
        text = VALID_CONTRACT.replace("Edge policy: stair-step", "Edge policy: smooth")
        self.assertTrue(any("edge policy" in e for e in checker.validate_contract(text)))

    def test_bad_face_value_rule_fails(self) -> None:
        text = VALID_CONTRACT.replace("Face value rule: directional light", "Face value rule: by taste")
        self.assertTrue(any("face value rule" in e for e in checker.validate_contract(text)))

    def test_missing_provenance_fails(self) -> None:
        text = VALID_CONTRACT.replace("Provenance: AI-assisted", "Provenance: human-made")
        self.assertTrue(any("provenance" in e for e in checker.validate_contract(text)))


class VoxelAuditTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("prop.md", "character.md", "structure.md"):
            path = SKILL / "tests" / name
            self.assertEqual([], scorer.validate_score(path.read_text(encoding="utf-8")), name)

    def test_valid_audit_passes(self) -> None:
        self.assertEqual([], scorer.validate_score(VALID_AUDIT))

    def test_weighted_overall(self) -> None:
        scores = {"Target-size read": 90, "Rotation read": 86, "Grid + voxel budget": 92}
        self.assertEqual(89, scorer.overall_score(scores))

    def test_low_overall_fails(self) -> None:
        text = VALID_AUDIT.replace("Target-size read: 90", "Target-size read: 60")
        text = text.replace("Rotation read: 86", "Rotation read: 60")
        text = text.replace("Grid + voxel budget: 92", "Grid + voxel budget: 60")
        self.assertTrue(any("overall audit score" in e for e in scorer.validate_score(text)))

    def test_low_level_fails(self) -> None:
        text = VALID_AUDIT.replace("Rotation read: 86", "Rotation read: 55")
        self.assertTrue(any("below the minimum" in e for e in scorer.validate_score(text)))

    def test_no_verification_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen", "Verification: none")
        self.assertTrue(any("cannot be verified" in e for e in scorer.validate_score(text)))

    def test_missing_field_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen\n", "")
        self.assertTrue(any("missing audit field" in e for e in scorer.validate_score(text)))


if __name__ == "__main__":
    unittest.main()
