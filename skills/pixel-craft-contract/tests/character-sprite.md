# Fictional Session: Courier Sprite

Dry-run eval for a character sprite. No example sprite or showcase art is used.

## 1. Brief

> "Make a 48x64 px courier sprite, readable at 64 px. Fixed 12-color palette. Selective outline. Dither only on the coat shadow. No anti-aliasing, no mirrored wear, scarf on the left shoulder only."

Captured: canvas = 48x64 px; target = 64 px; palette = fixed, 12 colors; outline = selective; dither = causal on coat shadow; asymmetry = left scarf. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Mirror the scarf to both shoulders | Forbidden | Left shoulder only |
| Copy highlight to both eyes | Forbidden | Handed light, not symmetry |
| Dither across the whole coat | Forbidden | Shadow only |
| Subpixel strap highlight | Forbidden | Must survive at 1x |
| Outline every interior panel | Forbidden | Selective outline |
| Add a 13th palette color | Forbidden | Fixed palette |

## 3. Craft contract

```text
Intent: A courier readable at a glance, with a left-shoulder scarf.
Medium: pixel art
Canvas size: 48x64 px
Target screen size: 64 px
Palette source: fixed
Palette count: 12
Outline policy: selective
Dither policy: causal
Scale rule: nearest-neighbor only, no anti-aliasing
Silhouette signature: tilted head with scarf mass on the left shoulder
Mirror decision: head bilateral baseline; scarf and highlight authored one-sided
Duplication decision: paired boots by anatomy, no copied marks
Assumptions: dither appears only on the coat shadow; no animation frames
Invariants: 48x64 px, 12 colors, left scarf, reads at 64 px
Edit authorization: new sprite; freeze silhouette after approval
Provenance: AI-assisted
```

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect canvas → block silhouette at 1x → build value hierarchy → add causal pixels → apply selective outline → add two-step dither on coat shadow → check palette → inspect at 1x and target zoom → export at native size.

## 5. Audit

- 1x: face reads and scarf asymmetry is visible.
- Target zoom: no subpixel marks; dither stays ordered.
- Palette + grid: twelve colors only; no mirrored highlight.
- If the render cannot be seen, ask the user to confirm both views.

## Audit score

1x readability: 88
1x readability evidence: idle pose reads at 32 px
Target zoom read: 86
Target zoom read evidence: face and hand pixels stay on-grid at 4x zoom
Palette + grid discipline: 90
Palette + grid discipline evidence: 16 colors, no subpixel shading
Verification: user-confirmed

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example sprite was used as a standard.
