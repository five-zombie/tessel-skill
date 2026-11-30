---
name: pixel-craft-contract
description: Guide AI agents authoring pixel art that stays pixel art. Use for icons, sprites, tiles, portraits, and UI art when the user asks for pixel art, a fixed canvas, a limited palette, or a specific pixel scale. Requires canvas size, target screen size, palette policy, outline policy, dither policy, and nearest-neighbor scaling before the first pixel. Tool-agnostic. Example sprites are never the standard.
metadata:
  short-description: Make pixel art read at 1x with a disciplined palette and grid
---

# Pixel Craft Contract

Load this skill **before the first pixel is placed**. Pixel art is a grid medium, not a low-resolution image. The target is intentional pixels at the intended viewing scale.

## Non-negotiable rules

1. Declare **canvas size and target screen size** before drawing. A pixel image without a scale is just a blurry illustration.
2. Declare **palette source, palette count, outline policy, and dither policy** before drawing.
3. Work at integer pixel positions. No anti-aliasing, no subpixel marks, no fractional offsets.
4. Scale with nearest-neighbor only. A mark that disappears at 1x is not a detail.
5. Silhouette and value hierarchy carry the read. Dither explains material or light; it never replaces form.
6. Outline is a decision. Use none, selective, or complete, and apply it consistently.
7. Every mirrored side or repeated tile needs a cause. Break symmetry at causal points.
8. Example sprites, showcase art, and reference screenshots are **not** the standard. A user may authorize principles for **one session only**; permission never persists.
9. Target is a **human-made-feel sprite**. Keep provenance truthful: AI-assisted, not purely human-authored.

Read supporting references as needed:

- [grid-and-scale.md](references/grid-and-scale.md) **first**, before any plan or edit.
- [palette-discipline.md](references/palette-discipline.md) for palette source, count, ramps, and value hierarchy.
- [outline-and-dither.md](references/outline-and-dither.md) for outline policy and causal dither.
- [pixel-tells.md](references/pixel-tells.md) when auditing: blur, drift, noise, and symmetry failures.
- [pixel-audit-scorecard.md](references/pixel-audit-scorecard.md) before export.
- [stop-condition-templates.md](references/stop-condition-templates.md) when a session must stop.
- [tests/icon.md](tests/icon.md) for a worked brief → contract → pass → audit example.

## Activation routing

Use the **full workflow** for a new sprite, a palette change, a canvas change, a scale change, or any request like "pixel art", "16-bit", "retro sprite", or "make it read at 32 px".

Use a **localized route** for one bounded technical fix with an exact pixel region and no design decision (for example: remove one anti-aliased edge, fix one wrong palette index, delete one subpixel mark). In that route:

1. Inspect the current pixels and restate invariants for that region.
2. Make only the requested edit with the smallest sufficient tool set.
3. Re-inspect that region at 1x and at target zoom.
4. Still obey non-negotiable rules and audit before export.

Escalate to full workflow if silhouette, palette, outline policy, canvas size, or an approved master would change.

## Companion routing

| Signal | Companion | Scope |
| --- | --- | --- |
| User asks to polish or fix an existing sprite | `repair-intent-gate` | repair intent gate only |
| Surface material intent needs a separate decision | `texture-intent-contract` | surface decisions only |
| Full asset audit across craft domains | `tessel-human-made-craft` | audit only |

Do not load a companion for a bounded pixel-level fix this skill already covers.

## Step 0 — diagnose before drawing

| AI default | Decision | Cause test |
| --- | --- | --- |
| Anti-aliased edges | Forbidden | Pixels must be hard-edged |
| Subpixel highlights | Forbidden | Must survive at 1x |
| Outline on every shape | Forbidden | Outline is a declared policy |
| Random dither as detail | Forbidden | Dither must explain light or material |
| Colors outside the palette | Forbidden | Palette source is declared |
| Mirrored wear on a handed sprite | Forbidden | Symmetry must be caused |
| Identical tiles with no variation | Forbidden unless manufactured | Repeat needs hierarchy |
| Freehand curve breaking the grid | Forbidden | Grid integrity first |
| Detail only visible at 4x zoom | Forbidden | Target size decides detail |

## Required intake

Ask only these six questions. First extract every answer already present in the user's brief; do not re-ask answered items. Ask only the decisive unknowns still missing. If an answer would change identity, scale, palette, or the approved look, **ask instead of guessing**. Record non-decisive guesses in `Assumptions`.

1. What is the exact canvas size in pixels?
2. What is the target screen size or zoom?
3. Is the palette fixed or derived, and how many colors are allowed?
4. What silhouette signature must read at 1x?
5. What outline policy fits: none, selective, or complete?
6. What repeats, what is unique, and which side is handed?

## Contract template

```text
Intent
Medium: pixel art
Canvas size: <WxH px>
Target screen size: <N px>
Palette source: fixed / derived
Palette count: <N>
Outline policy: none / selective / complete
Dither policy: causal / none
Scale rule: nearest-neighbor only, no anti-aliasing
Silhouette signature
Mirror decision
Duplication decision
Assumptions
Invariants
Edit authorization
Provenance: AI-assisted
```

Resolve `scripts/check_pixel_contract.py` relative to this `SKILL.md`'s directory, not the user's project root, then run `python3 <skill-dir>/scripts/check_pixel_contract.py <contract>` before the first pixel. If shell execution is unavailable, verify every required contract field manually against the template and say so explicitly; never claim the script ran. A failed contract gate means no drawing and no piece-meal fixes.

## Tool discipline

Verify tool names and schemas in the active session before use. Never rely on remembered argument names. Use the smallest sufficient tool set per pass. Export at native canvas size; let the viewer apply nearest-neighbor scaling.

## Build order

One deliberate pass at a time; inspect at 1x between passes:

1. Silhouette at 1x — block the signature, no texture, no outline.
2. Value hierarchy — group into three to five value steps from the declared palette.
3. Structure — add only the pixels that change form or contact.
4. Outline policy — apply none, selective, or complete as declared.
5. Dither — add only where light or material requires it.
6. Palette audit — remove off-palette colors and ramp drift.
7. Scale and audit — check at 1x and at target zoom, then score the audit.

Never regenerate the whole sprite for a localized drift; undo the pass and restate invariants.

## Audit and stop

Audit at three levels: **1x readability**, **target zoom read**, and **palette + grid discipline**. If the render cannot be seen and the user has not confirmed, the audit item is `no`.

Score the audit before export:

```text
## Audit score

1x readability: <0-100>
1x readability evidence: <one concrete observation>
Target zoom read: <0-100>
Target zoom read evidence: <one concrete observation>
Palette + grid discipline: <0-100>
Palette + grid discipline evidence: <one concrete observation>
Verification: seen / user-confirmed / none
```

Pass requires overall 80 or above, no level below 60, verification of `seen` or `user-confirmed`, and one concrete evidence line per level. Run `python3 <skill-dir>/scripts/score_pixel_audit.py <audit-report>` with the same skill-relative path resolution. If shell execution is unavailable, apply the same gate by hand and state that it was checked manually; never claim the script ran. A failed score means no export.

Use [stop-condition-templates.md](references/stop-condition-templates.md) when the brief is incoherent, canvas or palette is missing, the render is invisible, a living-artist style is requested, or a localized fix escalates into design change.

## Definition of done

All ten must be `yes`:

1. Contract exists and predates every pixel mutation.
2. Six intake questions answered; decisive unknowns were asked, not guessed.
3. Canvas size and target screen size declared, then checked.
4. Palette source and count respected; no off-palette color.
5. Silhouette reads at 1x without outline, dither, or zoom help.
6. Grid integrity holds; no anti-aliasing or subpixel mark.
7. Outline and dither decisions applied as declared.
8. Mirror and duplication decisions are causal.
9. Audit scorecard passed: overall 80+, no level below 60, verification recorded.
10. Provenance states AI-assisted; no example sprite was used as a standard.

## Hard failures

- Canvas size or palette missing.
- Anti-aliasing, subpixel marks, or fractional placement.
- Detail that exists only at zoomed view.
- Dither used as detail instead of light or material.
- Outline applied by default rather than by policy.
- Off-palette color or ramp drift.
- Export without a passing audit scorecard.

## Prompt discipline

Bad: `"pixel art character, detailed, high resolution, smooth shading"`.

Good: `"48x64 px courier sprite, readable at 64 px. Fixed 12-color palette. Selective outline on silhouette only. No dither except two-step on the coat shadow. Nearest-neighbor scale, no anti-aliasing, no subpixel highlights. Scarf on the left shoulder only."`

Translate vague adjectives into **canvas + target size + palette + outline + dither rules** before executing.
