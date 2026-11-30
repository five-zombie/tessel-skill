"""Unit tests for the pixel art contract and audit gates."""

from __future__ import annotations

import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "pixel-craft-contract"


def _load(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker = _load("check_pixel_contract", SKILL / "scripts" / "check_pixel_contract.py")
scorer = _load("score_pixel_audit", SKILL / "scripts" / "score_pixel_audit.py")

VALID_CONTRACT = """Intent: Test icon.
Medium: pixel art
Canvas size: 32x32 px
Target screen size: 32 px
Palette source: fixed
Palette count: 8
Outline policy: selective
Dither policy: none
Scale rule: nearest-neighbor only, no anti-aliasing
Silhouette signature: a capped flask
Mirror decision: centered, no mirrored wear
Duplication decision: no repeats
Assumptions: outline on silhouette only
Invariants: 32x32 px, 8 colors
Edit authorization: new icon
Provenance: AI-assisted
"""

VALID_AUDIT = """## Audit score

1x readability: 90
1x readability evidence: icon reads at native size
Target zoom read: 86
Target zoom read evidence: outline survives 4x zoom
Palette + grid discipline: 92
Palette + grid discipline evidence: 12 colors on-grid
Verification: seen
"""


class PixelContractTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("icon.md", "character-sprite.md", "tile-set.md"):
            path = SKILL / "tests" / name
            self.assertEqual([], checker.validate_contract(path.read_text(encoding="utf-8")), name)

    def test_valid_contract_passes(self) -> None:
        self.assertEqual([], checker.validate_contract(VALID_CONTRACT))

    def test_missing_canvas_fails(self) -> None:
        text = VALID_CONTRACT.replace("Canvas size: 32x32 px", "Canvas size: small")
        self.assertTrue(any("canvas size" in e for e in checker.validate_contract(text)))

    def test_bad_palette_source_fails(self) -> None:
        text = VALID_CONTRACT.replace("Palette source: fixed", "Palette source: arbitrary")
        self.assertTrue(any("palette source" in e for e in checker.validate_contract(text)))

    def test_bad_outline_policy_fails(self) -> None:
        text = VALID_CONTRACT.replace("Outline policy: selective", "Outline policy: maybe")
        self.assertTrue(any("outline policy" in e for e in checker.validate_contract(text)))

    def test_antialiasing_scale_rule_fails(self) -> None:
        text = VALID_CONTRACT.replace(
            "Scale rule: nearest-neighbor only, no anti-aliasing",
            "Scale rule: bilinear smoothing allowed",
        )
        self.assertTrue(any("scale rule" in e for e in checker.validate_contract(text)))

    def test_missing_provenance_fails(self) -> None:
        text = VALID_CONTRACT.replace("Provenance: AI-assisted", "Provenance: human-made")
        self.assertTrue(any("provenance" in e for e in checker.validate_contract(text)))


class PixelAuditTests(unittest.TestCase):
    def test_shipped_evals_pass(self) -> None:
        for name in ("icon.md", "character-sprite.md", "tile-set.md"):
            path = SKILL / "tests" / name
            self.assertEqual([], scorer.validate_score(path.read_text(encoding="utf-8")), name)

    def test_valid_audit_passes(self) -> None:
        self.assertEqual([], scorer.validate_score(VALID_AUDIT))

    def test_weighted_overall(self) -> None:
        scores = {"1x readability": 90, "Target zoom read": 86, "Palette + grid discipline": 92}
        self.assertEqual(89, scorer.overall_score(scores))

    def test_low_overall_fails(self) -> None:
        text = VALID_AUDIT.replace("1x readability: 90", "1x readability: 60")
        text = text.replace("Target zoom read: 86", "Target zoom read: 60")
        text = text.replace("Palette + grid discipline: 92", "Palette + grid discipline: 60")
        self.assertTrue(any("overall audit score" in e for e in scorer.validate_score(text)))

    def test_low_level_fails(self) -> None:
        text = VALID_AUDIT.replace("Target zoom read: 86", "Target zoom read: 55")
        self.assertTrue(any("below the minimum" in e for e in scorer.validate_score(text)))

    def test_no_verification_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen", "Verification: none")
        self.assertTrue(any("cannot be verified" in e for e in scorer.validate_score(text)))

    def test_missing_field_fails(self) -> None:
        text = VALID_AUDIT.replace("Verification: seen\n", "")
        self.assertTrue(any("missing audit field" in e for e in scorer.validate_score(text)))


if __name__ == "__main__":
    unittest.main()
