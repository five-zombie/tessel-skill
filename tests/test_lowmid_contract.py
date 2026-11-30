"""Unit tests for the low-mid poly contract gate."""

from __future__ import annotations

import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKER_PATH = ROOT / "skills" / "low-mid-poly-craft" / "scripts" / "check_contract.py"

spec = importlib.util.spec_from_file_location("check_contract", CHECKER_PATH)
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

SCORER_PATH = ROOT / "skills" / "low-mid-poly-craft" / "scripts" / "score_audit.py"

score_spec = importlib.util.spec_from_file_location("score_audit", SCORER_PATH)
assert score_spec is not None and score_spec.loader is not None
scorer = importlib.util.module_from_spec(score_spec)
score_spec.loader.exec_module(scorer)

VALID_CONTRACT = """Intent: Test prop.
Medium: low-mid poly, 100 triangles max.
Budget allocation: body 60 / joint 30 / hidden 10.
Target screen size: 200 px.
Silhouette signature: a notch.
Facet hierarchy: planar body, meso joint.
Edge strategy: hard at panels, smooth at barrel.
Material count: 2.
Topology rules: quads at joint.
Assumptions: static prop.
Source of truth: craft.
Mirror decision: one side only.
Duplication decision: no repeats.
References: none supplied.
Invariants: 100 triangles max.
Edit authorization: new prop.
Provenance: AI-assisted.

## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
| body | hard | none | flat per plane | brass |
| joint | smooth | 1 loop | smooth | glass |
"""


class ContractGateTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("camera-prop.md", "character-bust.md", "stone-arch.md"):
            path = ROOT / "skills" / "low-mid-poly-craft" / "tests" / name
            self.assertEqual([], checker.validate_contract(path.read_text(encoding="utf-8")), name)

    def test_valid_contract_passes(self) -> None:
        self.assertEqual([], checker.validate_contract(VALID_CONTRACT))

    def test_over_budget_fails(self) -> None:
        text = VALID_CONTRACT.replace("body 60 / joint 30 / hidden 10", "body 80 / joint 40 / hidden 10")
        self.assertTrue(any("exceeds budget" in e for e in checker.validate_contract(text)))

    def test_missing_edge_map_fails(self) -> None:
        text = VALID_CONTRACT.split("## Edge map", 1)[0]
        self.assertTrue(any("Edge map" in e for e in checker.validate_contract(text)))

    def test_missing_target_size_fails(self) -> None:
        text = VALID_CONTRACT.replace("Target screen size: 200 px.", "Camera distance: close.")
        self.assertTrue(any("target screen size" in e for e in checker.validate_contract(text)))


VALID_AUDIT = """## Audit score

Target-size read: 90
Target-size read evidence: silhouette reads at 200 px
Turntable read: 86
Turntable read evidence: joint clean at 180 degrees
Topology + budget: 92
Topology + budget evidence: 1,000 tris within budget
Verification: seen
"""


class AuditScoreTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("camera-prop.md", "character-bust.md", "stone-arch.md"):
            path = ROOT / "skills" / "low-mid-poly-craft" / "tests" / name
            self.assertEqual([], scorer.validate_score(path.read_text(encoding="utf-8")), name)

    def test_valid_audit_passes(self) -> None:
        self.assertEqual([], scorer.validate_score(VALID_AUDIT))

    def test_weighted_overall(self) -> None:
        scores = {"Target-size read": 90, "Turntable read": 86, "Topology + budget": 92}
        self.assertEqual(89, scorer.overall_score(scores))

    def test_low_overall_fails(self) -> None:
        text = VALID_AUDIT.replace("Target-size read: 90", "Target-size read: 60")
        text = text.replace("Turntable read: 86", "Turntable read: 60")
        text = text.replace("Topology + budget: 92", "Topology + budget: 60")
        self.assertTrue(any("overall audit score" in e for e in scorer.validate_score(text)))

    def test_low_level_fails(self) -> None:
        text = VALID_AUDIT.replace("Turntable read: 86", "Turntable read: 55")
        self.assertTrue(any("below the minimum" in e for e in scorer.validate_score(text)))

    def test_no_verification_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen", "Verification: none")
        self.assertTrue(any("cannot be verified" in e for e in scorer.validate_score(text)))

    def test_missing_field_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen\n", "")
        self.assertTrue(any("missing audit field" in e for e in scorer.validate_score(text)))

    def test_missing_evidence_fails(self) -> None:
        text = VALID_AUDIT.replace("Target-size read evidence: silhouette reads at 200 px\n", "")
        self.assertTrue(any("missing concrete evidence" in e for e in scorer.validate_score(text)))


if __name__ == "__main__":
    unittest.main()
