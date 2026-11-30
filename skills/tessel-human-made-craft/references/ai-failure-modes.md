# AI Failure Modes in Tessel Design

Diagnose these **before** the brief is turned into tool calls. The question is not "does this look detailed?" but "would a human have made this decision, and why?"

This standard is defined here. Bundled Tessel `examples/` assets and showcase sky assets are not references, not calibration, and not evidence of quality. Default: **sky example assets are never the standard**. For sky-specific causes, read [sky-assets.md](sky-assets.md).

## 1. Duplication — copy-paste used as design

**Default AI move:** fill space by cloning a part (`scene_duplicate_node`, repeated `mesh_create_primitive`, repeated voxel fills, repeated sprite stamps).

**Symptoms**

- Repeated modules with identical size, spacing, rotation, and wear: windows, rivets, scales, leaves, tiles, feathers, grass tufts, background buildings.
- Every copy carries the *same* chip, dirt, or highlight — damage did not happen locally.
- `scene_duplicate_node` is the final state, not a starting point.
- Two characters in one scene share identical idle poses and timing.
- All parts share one roughness/metallic/texture scale regardless of material.

**Test:** pick two repeated elements. Ask: "What physical or narrative cause makes these identical?" If the only answer is "the loop was easier," it is a failure.

**Repair**

- Use duplication only as a rough starting block, then vary one causal attribute per copy: scale (`scene_set_node_transform`), placement/rotation, wear location (`mesh_paint_spot`, `voxel_set_voxels`, `pixel_draw`), or palette slot (`palette_set_color`).
- Establish hierarchy: a hero element gets more decision density; filler gets less. Uniform attention is a tell.
- For multiple characters, author the second pose separately (`character_set_bone_pose`, `character_set_clip_layer`) instead of copying keyframes.
- Watch `mesh_preflight` for duplicate node names and `scene_inspect` for identical transforms.

## 2. Mirroring — the tool is fine; the placement is the problem

**Default AI move:** mirror a character or object to "complete" it quickly, then call it done.

**Mirroring is not bad.** It is correct for bilaterally symmetric manufactured or anatomical subjects: a helmet shell, a torii gate, a bucket, a chest, a torso rig, a front-facing neutral idle, a cloth grid before wind is applied. The failure is applying it where the subject has handedness, a dominant side, a one-sided story beat, or a motivated light source.

**Symptoms**

- A one-handed action, weapon hold, wound, patch, or carried object is mirrored to the other side.
- A profile or three-quarter pose is mirrored into a flat front-facing symmetry.
- `mirror_x` / `mirror_y` / `mirror_z` on a pixel sprite, voxel volume, or sculpt stroke whose subject is not bilateral.
- Mirroring across the wrong plane: `mesh_mirror` before `mesh_apply_transform` bakes the pivot into world space and mirrors around the wrong axis; off-center voxel volumes mirrored through the origin.
- Mirrored texture/UV that flips text, logos, stitch direction, or weaving direction.
- Mirrored animation: `character_pose_preset` with mirror on an asymmetric action, or copied keyframes that make both arms move identically when only one should act.
- Symmetric light and shadow on an asymmetric form — the shading contradicts the stated key light.

**Tests before using any mirror flag**

1. Does the subject have a dominant hand, a one-sided prop, a wound, a approached-from-one-side light, or a profile viewpoint? → **no full mirror.**
2. Is the mirror axis in the correct local space? Use `mesh_apply_transform` before `mesh_mirror` when world-space symmetry is intended; confirm with `mesh_inspect` and `scene_set_node_transform` with `dry_run=true`.
3. Will mirroring also copy marks that should stay local — wear, dirt, ink weight, text, shadows? → mirror geometry as a baseline, then add marks locally.
4. Can I explain the symmetry as manufacture, anatomy, or composition? If not, remove it.

**Repair**

- Disable the symmetry flag and place the variation directly: `pixel_draw` (mirror_x=false), `voxel_set_voxels` (mirror_* false), `mesh_sculpt_stroke` (mirror_x=false), `mesh_set_vertex` / `mesh_move_vertices`, `mesh_paint_spot`.
- Keep mirroring as a **baseline**, then break it at 1–3 causal points: the hand that holds the tool, the shoulder that bears weight, the corner that was bumped, the side facing the key light.
- For animation, pose each side deliberately with `character_set_bone_pose` (use `dry_run=true` to preview), then snapshot with `character_snapshot_pose_to_keyframe`. Reserve `character_pose_preset` mirror for symmetric idle/pose variants.
- For NPR work, check that `mesh_set_crease_edges` and `mesh_set_vertex_colors` were not mirrored onto edges that should not carry ink.

## 3. Other recurring generative tells

For the full symptom catalog by composition, anatomy, lighting, texture, medium, story, and motion, see [visual-ai-tells.md](visual-ai-tells.md). The short list here is a reminder, not the complete audit.

- **Wrong medium grammar.** The AI picks the easiest medium instead of the brief's medium: a low-poly prop where pixel was requested, a character rig for a static sky, or a voxel grid on a hand-inked sprite. Lock the medium in the contract before building.
- **Reference-as-standard drift.** Treating a bundled example, a showcase sky asset, or a user reference's exact arrangement as the target. References may inform principles only; explicit permission is session-local.
- **Silent decisive assumption.** Filling identity, crop, handedness, era, or culture with a guess. If it decides the silhouette or meaning, ask.
- **Source-of-truth contradiction.** Adding wear, dirt, or hand marks to a surface whose stated source of truth cannot produce them. Capture and craft decisions come before surface marks.
- **Sky default tell.** A generic blue gradient plus scattered cloud stamps, or mirrored weather. See [sky-assets.md](sky-assets.md) for cause-based repair.
- **Uniform detail.** Micro-noise, bevel, texel density, or roughness applied everywhere. Silence in some regions is authored; uniformity is procedural.
- **Generic bevel.** `mesh_bevel` on every edge regardless of whether the object was manufactured or carved. Prefer selective `mesh_inset_face` / `mesh_extrude_face` / `mesh_add_modifier` with intent.
- **Over-centering and generic camera.** Subject dead-center, iso view by reflex, no crop or negative-space decision. Use `camera_set_pose` / `camera_preset` deliberately; use `viewport_screenshot` to verify.
- **Ungrounded contact.** Floating props, feet not on terrain, shadows disconnected from the caster. Use `character_clamp_clip_to_floor` and `scene_set_lighting`.
- **Material collapse.** Wood, cloth, metal, and skin sharing one hue family, one roughness, one highlight. Set each via `palette_set_color` / `mesh_set_material` according to material behavior.
- **Slop naming and metadata.** "Object_1", "Mesh_2_copy". Use `scene_rename_node` and `scene_set_node_metadata` extras with functional names.
- **False provenance.** Describing an AI-assisted asset as purely human-authored. State the assisted workflow truthfully in the project notes.

## Detection protocol (first pass of every session)

1. Write the AI's likely default move for this brief in one sentence, including the likely wrong medium and, for sky, gradient-plus-stamps.
2. Mark it **permitted** only if a cause exists in the subject's physics, manufacture, anatomy, story, or stated light source.
3. Decide capture vs craft, then put the decision in the contract: `No mirror_* on <region>; duplication permitted for <elements> only, varied by <attribute>; medium = <mode>; references = principles only.`
4. Verify with `scene_inspect`, `pixel_inspect` / `voxel_inspect` / `mesh_inspect`, `character_inspect_clip`, `silhouette_check`, and `luminance_value_check`. Scene state alone is not visual proof; ask the user to confirm if you cannot see the render.
