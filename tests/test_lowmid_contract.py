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


if __name__ == "__main__":
    unittest.main()
