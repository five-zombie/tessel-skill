# Fictional Session: Stone Tile Set

Dry-run eval for tile discipline. No example sprite or showcase art is used.

## 1. Brief

> "Make a 16x16 px cut-stone tile set, readable at 16 px. Derive a 6-color palette. No outline, no dither. Tiles should repeat as a quarry process but stay unique by cut direction."

Captured: canvas = 16x16 px; target = 16 px; palette = derived, 6 colors; outline = none; dither = none; repetition = manufactured with cut variation. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Give every tile a different ramp | Forbidden | One material, one ramp |
| Outline each tile face | Forbidden | Outline policy is none |
| Add checkerboard dither | Forbidden | Dither policy is none |
| Copy one tile four times | Forbidden | Variation by cut direction required |
| Edge pixels that do not align | Forbidden | Seam is a grid failure |
| Add a seventh color on one tile | Forbidden | Palette is derived then fixed |

## 3. Craft contract

```text
Intent: A cut-stone set that tiles without visible seams.
Medium: pixel art
Canvas size: 16x16 px
Target screen size: 16 px
Palette source: derived
Palette count: 6
Outline policy: none
Dither policy: none
Scale rule: nearest-neighbor only, no anti-aliasing
Silhouette signature: a diagonal cut across the upper third
Mirror decision: no mirrored chip; cut direction varies by tile
Duplication decision: tiles repeat by quarry process, varied by cut direction
Assumptions: four variants share one ramp; edges align on the shared grid
Invariants: 16x16 px, 6 colors, seamless edges, reads at 16 px
Edit authorization: new tile set; freeze ramp after approval
Provenance: AI-assisted
```

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect grid → block first tile at 1x → derive and record 6-color ramp → author four cut variants → align edge pixels → check seams at 1x → inspect at target zoom → export at native size.

## 5. Audit

- 1x: cut direction reads without outline.
- Target zoom: all four tiles use the same ramp; no seams.
- Palette + grid: six colors only; edge pixels aligned.
- If the render cannot be seen, ask the user to confirm both views.

## Audit score

1x readability: 90
1x readability evidence: tile seam reads at native 16 px
Target zoom read: 92
Target zoom read evidence: all four overlays align at 4x zoom
Palette + grid discipline: 88
Palette + grid discipline evidence: 12 colors shared across the set
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example sprite was used as a standard.
