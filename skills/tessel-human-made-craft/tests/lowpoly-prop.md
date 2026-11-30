# Fictional Session: Low-Poly Hand Lantern

Dry-run eval for low-poly mode. Uses no Tessel `examples/` asset and no showcase sky asset. **Sky example assets are never the standard** by default.

## 1. Brief

> "Make a handcrafted low-poly brass lantern prop for a 3/4 view, exported as glb. Frosted glass panels, warm internal light, visible hinge on the left side. Wear only where a hand actually grips the handle. No bevel on every edge."

Captured: audience = 3D game prop; mode = `lowpoly`; final view = 3/4; moment = resting on a surface; palette = brass + frosted glass + warm emitter; assumptions = "handcrafted" means authored facets and local wear, not uniform distress. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Choose voxel because blocks are easy | Forbidden | Brief asks low-poly facets, not discrete grid logic |
| Bevel every edge | Forbidden | Manufactured lantern has intentional hard rims; bevel only touched handle edges |
| Collapse brass, glass, and flame into one warm hue | Forbidden | Different materials behave differently |
| Mirror hinge and wear to both sides | Forbidden | Hinge is left-side; hand contact is one-sided |
| Repeat rivets identically | Permitted with hierarchy | Manufacture explains repetition; vary only local wear by handling side |

## 3. Craft contract (condensed)

```text
Intent: Old brass lantern that still works.
Moment: Resting, warm light on inside frosted panels.
Medium: Low-poly mesh, planar facets, glb export.
Assumptions: 3/4 view; left hinge; wear from hand contact only.
Source of truth: craft/manufacture; wear only where grip or hinge friction occurs.
Composition: 3/4 view, base grounded, handle readable.
Light and color: Internal warm emitter; no second key; brass darker than glass glow.
Surface and marks: Finger polish on handle top, hinge scuff on left only.
Reality rules: Panels seated in frame; flame has source; object can stand.
Controlled irregularity: One handle edge slightly polished; one panel darker from soot.
Restraint: No global bevel, no uniform grime, no text.
Invariants: Left hinge, 4 panels, grounded base, material separation.
Mirror decision: Body shell may be symmetric about its vertical axis; hinge and wear are never mirrored.
Duplication decision: Rivets may repeat as manufacture; each copy varies only by wear caused by handling side.
References: None supplied; examples/ not a standard.
Edit authorization: New asset; freeze silhouette after approval.
Provenance: AI-assisted.
```

## 4. Prompt translation and tool pass

Good prompt line: "Low-poly brass lantern, 3/4 view, four frosted panels, left-side hinge, warm internal light, finger polish only on handle top."

Call MCP `tools/list` first. Smallest sufficient set: `scene_set_mode(lowpoly)`, `palette_set_color`, `mesh_create_primitive` / `mesh_create_lathe` for frame, `mesh_set_vertex`, `mesh_extrude_face` / `mesh_inset_face` for panels, `mesh_set_material`, `mesh_paint_spot` for local wear, `mesh_validate_topology`, `mesh_preflight`, `viewport_set_shading_mode`, `viewport_screenshot`, `viewport_render_turntable_gif`, `project_save`, `project_export(glb)`.

## 5. Audit plan

- Silhouette at a glance: lantern reads as a lantern, not a cube stack; base grounded.
- Normal size: one emitter source; brass and glass distinct; no all-edge bevel.
- Enlarged: hinge on left only; wear at handle contact; no wear on interior concave rims.
- If render cannot be seen, ask the user to confirm all three scales.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example asset was used as a reference.
