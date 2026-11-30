# Fictional Session: Brief → Contract → Tool Pass → Audit

This is a dry-run test of the workflow. It uses no Tessel `examples/` asset and no showcase sky asset. **Sky asset contoh ngak boleh jadi standard.**

## 1. User brief (fictional)

> "I need a small dusk sky texture for a pixel-art background. Sun is low on the left, just below the horizon. It should feel observed and calm, not a generic blue gradient with cloud stickers. Final use is a 64×32 tile viewed at 1:1. No text."

## 2. Intake and stop-condition check

Captured from the brief:

- Audience / placement: pixel-art background tile, 64×32, viewed at 1:1.
- Mode: `pixel` (sky texture, not skydome, not character).
- Moment: just after sunset; sun low left, near/below horizon.
- Palette: not specified → ask before choosing a large palette; provisional constraint: restricted, warm near horizon, cooler at zenith.
- Assumptions: "calm" means low-contrast cloud bands, not no clouds; "observed" means light field logic, not photorealism. Both are recorded, not treated as facts if decisive.
- Decisive missing item: exact palette count. Ask the user. Do not build until answered or explicitly delegated.
- Reference supplied: none. Default stands: no example asset as standard.

For this dry run, assume the user answers: "12 colors max, you choose them."

## 3. Step 0 — failure-mode diagnosis

Likely AI defaults for this brief:

| Default move | Decision | Reason |
| --- | --- | --- |
| Blue → pale vertical gradient | Forbidden | No motivated sun position; dusk with low left sun needs a warm horizon and cooler upper field |
| Scatter identical cloud stamps | Forbidden | Repetition without wind/distance cause |
| Mirror clouds left/right | Forbidden | Weather is not bilateral; light comes from the left |
| Radial falloff around low-left sun | Permitted | Source-driven |
| Add uniform noise as "texture" | Forbidden | No causal particles; quiet regions must stay quiet |

Write these as `Mirror decision` and `Duplication decision` lines in the contract.

## 4. Craft contract (worked)

```text
Intent: Calm after-sunset backdrop that carries a low-left light source.
Moment: Sun just below the left horizon; warm band lingering at horizon.
Medium: Pixel texture, 64x32, 1:1 final view.
Assumptions: "calm" = low-contrast bands; "observed" = light-field logic. Palette delegated, max 12 colors.
Source of truth: capture (dusk light field) realized as craft (hand-placed pixels).
Composition: Full tile is sky; horizon implied by warm lower band, not a hard line.
Light and color: Single source low-left; warm near horizon, cooler at top; no second key.
Surface and marks: Distant cloud bands lower contrast; nearer band slightly darker at top edges.
Reality rules: Scattering brighter near sun; distance reduces contrast; wind moves bands left→right.
Controlled irregularity: One band breaks near left edge; one small gap in the upper band.
Restraint: No stars, no text, no bloom, no speckle.
Invariants: 64x32, max 12 palette slots, low-left source, no mirrored clouds.
Mirror decision: No mirror_x/mirror_y on clouds; radial falloff around low-left sun allowed.
Duplication decision: Cloud bands may repeat only with varied scale, value, and edge density by distance.
References: None supplied; examples/ and showcase sky assets are not standards.
Edit authorization: New asset; master not yet approved. After approval, only local band edits.
Provenance: AI-assisted; record the causal light/wind decisions in project notes.
```

## 5. Prompt translation (concrete, not quality soup)

Bad: "ultra-detailed cinematic handmade dusk sky, 8K, stunning."

Good: "64×32 pixel dusk sky tile, one low-left sun just below horizon, warm lower band, cooler upper field, three wind-aligned cloud bands with lower contrast farther away, no mirrored clouds, hand-placed pixels, max 12 colors."

That sentence maps directly to contract lines, then to tool arguments. It contains no untestable adjectives.

## 6. Tool pass plan (smallest sufficient set)

Call MCP `tools/list` first. Only then use names it returns. Expected shape from the current schema (verify at runtime):

1. `scene_inspect` → confirm empty/current scene.
2. `scene_set_mode` with `mode: "pixel"`.
3. `palette_set_color` → 10–12 slots, material/light-logical, not random pastels.
4. `pixel_create_canvas` with `width: 64`, `height: 32`.
5. `pixel_flood_fill` → base field from cool top to warm lower band using deliberate rows, not a smooth generated gradient.
6. `pixel_draw_line` / `pixel_draw_rect` → three wind-aligned cloud bands; `mirror_x: false`, `mirror_y: false`; vary value and edge density by distance.
7. `pixel_inspect` → inspect between passes; `history_undo` if a band drifts outside the contract.
8. Optional drift: `pixel_add_frame`, `pixel_set_onion_skin`, `pixel_set_fps`, then `pixel_inspect` per frame.
9. Audit: `viewport_set_shading_mode` with `luminance_value_check`, `viewport_screenshot` at 1:1.
10. Export: `project_save`, `project_export` with `png` (or `gif` if frames exist).

Do not explore unrelated mesh, character, or voxel tools for this asset.

## 7. Audit plan

- Silhouette at a glance: not applicable as a shape test; instead check the overall value field reads as dusk, not noon.
- Normal size: one source, low-left; no mirrored cloud symmetry; no text; 1:1 crop holds.
- Enlarged: no single-pixel speckle, no identical chips in repeated bands, no seam at tile edge.
- If the agent cannot see the render: ask the user to confirm the three scales; do not claim the audit passed from `pixel_inspect` alone.

## 8. Definition of done for this session

All ten items from `SKILL.md` are `yes`, plus:

- Palette count ≤ 12.
- No cloud stamp repeated without a distance/wind variation.
- No mirror flags used on clouds.
- Final PNG/GIF inspected at intended size.
- Project notes state AI-assisted provenance and the light/wind decisions.
