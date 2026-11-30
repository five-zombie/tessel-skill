# Fictional Session: Pixel Courier Sprite

Dry-run eval for pixel mode. Uses no Tessel `examples/` asset and no showcase sky asset. **Sky example assets are never the standard** even when the eval is not about sky.

## 1. Brief

> "Make a 32×32 pixel idle sprite for a 2D platformer courier. The character holds a letter in the right hand; the left hand is free. Viewed at 1:1, limited palette, no text. It should look deliberately drawn, not mirrored."

Captured: audience = 2D platformer; mode = `pixel`; final view = 32×32 at 1:1; moment = idle with right-hand letter; palette = restricted; assumptions = "idle" means one still pose, not a walk cycle. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Mirror the idle pose to both arms | Forbidden | Right hand holds the letter; subject is not bilateral in this action |
| Mirror torso pixels for symmetry | Permitted baseline only | Torso is bilaterally anatomical; break at the letter side |
| Repeat identical cloak folds | Forbidden | Folds follow gravity and body contact, not stamps |
| Scatter single-pixel "texture" | Forbidden | No causal source; quiet regions stay quiet |

## 3. Craft contract (condensed)

```text
Intent: Courier ready to move, letter held in right hand.
Moment: One-frame idle, slight weight on left leg.
Medium: Pixel sprite, 32x32, 1:1.
Assumptions: Idle = still pose; confirmed by brief wording.
Source of truth: craft (hand-placed sprite) following anatomy and grip mechanics.
Composition: Full body, no crop, feet anchored near bottom edge.
Light and color: One motivated key from upper left; restricted palette.
Surface and marks: Cloth folds only at shoulder, elbow, and waist contact.
Reality rules: Letter must be visibly gripped by right hand.
Controlled irregularity: Left shoulder slightly higher; cloak hem uneven by gravity.
Restraint: No text, no glow, no speckle.
Invariants: 32x32, right-hand grip, no mirrored arm.
Mirror decision: Torso baseline may be symmetric; arm/letter region never mirrored.
Duplication decision: No repeated fold stamps; each fold placed by joint cause.
References: None supplied; examples/ not a standard.
Edit authorization: New asset; freeze pose after approval.
Provenance: AI-assisted.
```

## 4. Prompt translation and tool pass

Good prompt line: "32×32 courier idle, letter gripped in right hand, left hand free, upper-left light, hand-placed pixels, no mirrored arms, limited palette."

Call MCP `tools/list` first. Smallest sufficient set: `scene_set_mode(pixel)`, `palette_set_color`, `pixel_create_canvas(32,32)`, `pixel_draw` / `pixel_draw_line` / `pixel_draw_rect` with `mirror_x: false` on arms, `pixel_inspect`, `project_save`, `project_export(png)`.

## 5. Audit plan

- Silhouette at a glance: right-hand grip reads; pose not flat-symmetric.
- Normal size: one light direction; no fold stamps; 1:1 crop intact.
- Enlarged: fingers connect to letter; no stray single pixels; no mirrored highlight.
- If render cannot be seen, ask the user to confirm all three scales.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example asset was used as a reference.
