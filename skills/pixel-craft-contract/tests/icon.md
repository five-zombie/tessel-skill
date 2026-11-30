# Fictional Session: App Icon

Dry-run eval for a small icon. No example sprite or showcase art is used.

## 1. Brief

> "Make a 32x32 app icon, readable at 32 px. Fixed 8-color palette. Selective outline on the silhouette only. No dither. Nearest-neighbor scale only."

Captured: canvas = 32x32 px; target = 32 px; palette = fixed, 8 colors; outline = selective; dither = none. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Anti-aliased circle edge | Forbidden | Grid medium requires hard steps |
| Outline on inner details | Forbidden | Selective outline only |
| Highlight at half-pixel | Forbidden | Must survive at 1x |
| Dither filler in shadow | Forbidden | Dither policy is none |
| Color outside palette | Forbidden | Fixed palette |
| 64x64 canvas downscaled | Forbidden | Canvas is declared 32x32 |

## 3. Craft contract

```text
Intent: A legible app icon, not a miniature illustration.
Medium: pixel art
Canvas size: 32x32 px
Target screen size: 32 px
Palette source: fixed
Palette count: 8
Outline policy: selective
Dither policy: none
Scale rule: nearest-neighbor only, no anti-aliasing
Silhouette signature: a capped flask with a notch on the upper right
Mirror decision: no mirrored wear; the icon is centered
Duplication decision: no repeated modules
Assumptions: outline applies to the silhouette only; no animation
Invariants: 32x32 px, 8 colors, reads at 32 px
Edit authorization: new icon; freeze silhouette after approval
Provenance: AI-assisted
```

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect canvas → block silhouette at 1x → assign value steps → add causal pixels → apply selective outline → check palette → inspect at 1x and target zoom → export at native size.

## 5. Audit

- 1x: flask reads with no outline or dither help.
- Target zoom: same pixels, nearest-neighbor only, no new noise.
- Palette + grid: eight colors only, integer coordinates, no anti-aliasing.
- If the render cannot be seen, ask the user to confirm both views.

## Audit score

1x readability: 92
1x readability evidence: 32x32 key icon reads at native size
Target zoom read: 88
Target zoom read evidence: 1px outline survives 4x nearest-neighbor zoom
Palette + grid discipline: 94
Palette + grid discipline evidence: 12 colors, no anti-aliased pixels
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example sprite was used as a standard.
