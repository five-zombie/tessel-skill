# Visual AI Tells — Catalog by Category

Use this when auditing any render, screenshot, sprite sheet, or export from Tessel. These are *symptoms*, not style preferences. A symptom is only cleared when its cause is explained or repaired. Never compare against Tessel's bundled `examples/` assets or showcase sky assets; **sky example assets are never the standard**. For sky details, use [sky-assets.md](sky-assets.md).

For duplication and mirroring specifically, read [ai-failure-modes.md](ai-failure-modes.md) first — this file expands the rest.

## 1. Composition and framing

| Tell | Why an AI does it | Check | Repair in Tessel |
| --- | --- | --- | --- |
| Subject dead-center, perfect hero symmetry | Safe default composition | `viewport_screenshot`, `silhouette_check` | `camera_set_pose`, `camera_preset`, `scene_set_node_transform` |
| No negative space, frame overfilled with "detail" | Filling space reads as effort | View at final crop size | Remove filler nodes; restrain in contract |
| Elements float or sit on an invisible plane | No contact reasoning | `luminance_value_check`, shadow check | `character_clamp_clip_to_floor`, `scene_set_lighting` |
| Background props repeat identically | Cheap scene population | `scene_inspect` for duplicate transforms | Vary with `scene_set_node_transform`, `mesh_set_face_material` |
| Perfectly parallel/orthogonal edges everywhere, or random angles with no logic | Procedural placement | `mesh_inspect`, silhouette read | Deliberate `mesh_set_vertex`, `mesh_translate_face` |
| Awkward crops cutting joints/limbs | Generator ignores frame edges | Inspect final crop | Recrop via camera, not via deletion |
| Everything equally sharp | No focal hierarchy | Normal-size screenshot | Keep quiet regions quiet; selective detail only |

## 2. Anatomy, pose, mechanics

| Tell | Check | Repair |
| --- | --- | --- |
| Fused/extra fingers, wrong joint bend, asymmetric eyes | Enlarged `viewport_screenshot`, `character_sample_pose` | `character_set_bone_pose` with `dry_run`, `character_solve_ik`, `mesh_set_vertex` |
| Stiff symmetric stance, equal weight on both legs, no contrapposto | `character_inspect_clip` | Author each side: pelvis tilt, offset root, `character_clamp_to_floor` |
| Hand not actually touching the prop, prop passes through body | Close-up at contact point | `character_solve_ik` with `pole_target`, `character_set_parent_switch_keyframe`, `character_set_socket` |
| Blank gaze / mismatched eye direction | Face close-up | `mesh_set_vertex`, `mesh_paint_line`, `mesh_set_vertex_colors` for NPR eyes |
| Clothing painted onto body with no folds at joints | `mesh_inspect`, normal-size read | `character_create_bone_grid`, `mesh_sculpt_stroke` crease at joints, `character_bake_cloth_wind` |
| Foot sliding, floating, or wrong ground height | `character_clamp_clip_to_floor`, turntable gif | `character_clamp_to_floor`, surface raycast grounding |
| Identical face/body on repeated characters | `scene_inspect` | Independent rig/pose per character via `character_set_clip_layer` |

## 3. Lighting, material, rendering

| Tell | Check | Repair |
| --- | --- | --- |
| Highlight direction contradicts key light; multiple keys | `luminance_value_check`, `scene_set_lighting` state | One motivated light; `mesh_set_material` roughness/metallic |
| Waxy/plastic skin, over-gloss, hyper-saturation | Enlarged material regions | `palette_set_color`, `mesh_set_material`, `scene_set_post_process` restraint |
| Unrelated materials share one hue/roughness/highlight | Per-material comparison | Separate `palette_set_color` entries per material behavior |
| Contact shadow missing or disconnected from caster | Normal-size screenshot | `scene_set_lighting`, cast/receive flags in `mesh_set_material` |
| AO baked evenly into impossible concave spots | `mesh_bake_maps` settings, close-up | Reduce `ao_darken`/`samples`; use `mesh_fill_smart_material` with causal cavity only |
| Emissive glow with no source | Check emissive values | `palette_set_color` / `mesh_set_material` emissive restraint |
| Glass/transmission with no thickness or refraction logic | Object close-up | `ior`, `transmission`, `double_sided` in `mesh_set_material` |
| Bloom/exposure used to hide weak form | Compare PBR vs NPR | `scene_set_post_process` off; fix silhouette instead |
| Palette too large, too pastel, or random | `scene_inspect` palette list | Restrict with `palette_set_color` to a material-logical set |

## 4. Texture and surface marks

| Tell | Check | Repair |
| --- | --- | --- |
| Uniform micro-noise / repeated speckles / pseudo-grain | Enlarged flat region | Remove or restrict to causal region; `mesh_paint_spot` locally |
| Evenly distributed scuffs and distress | Compare hero vs filler | Wear only at touch/weather points; `mesh_fill_smart_material` thresholds |
| Texture stretched or mirrored at seams, flipped text/logo | UV close-up, `mesh_validate_topology` | `mesh_set_uv_seams`, `mesh_normalize_texel_density`, `mesh_set_face_uvs` |
| One texture scale on all objects | Compare at same screen size | Per-object texel density; `mesh_normalize_texel_density` |
| Blurry patches mixed with sharp detail | `viewport_screenshot` at final size | Fix resolution/dilation in `mesh_bake_maps` / `mesh_fill_smart_material` |
| Edge wear on interior/concave surfaces | `mesh_inspect` face centers/normals | Repaint wear on convex touched corners only |
| Tiled repetition visible at distance | Turntable gif | Break with `mesh_paint_spot` / `voxel_set_voxels` at local points |

## 5. Medium consistency

| Tell | Check | Repair |
| --- | --- | --- |
| Pixel art with smooth gradients or anti-aliased glow | `pixel_inspect`, sprite sheet at 1:1 | Hand-place pixels with `pixel_draw`; limited palette |
| Low-poly with painterly/photographic texture | PBR + NPR comparison | Keep planar facets; use `mesh_fill_smart_material` sparingly |
| Smooth subdivision/bevel on every edge of a hard-surface prop | `mesh_inspect`, `silhouette_check` | Use selective `mesh_inset_face` / `mesh_extrude_face` / `mesh_add_modifier` |
| NPR hatching equal on all surfaces | `npr_sumie` screenshot | `mesh_set_vertex_colors`, `mesh_set_crease_edges` with ink hierarchy |
| Simultaneous cinematic blur and crisp outline | Render preview | One medium grammar; avoid mixing post-process signals |
| NPR Sumi-e with HDR bloom/exposure | Confirm bypass | Tessel already bypasses HDR in NPR; verify with `viewport_set_shading_mode` |

## 6. Semantics and story

| Tell | Check | Repair |
| --- | --- | --- |
| Garbled text, fake numerals/logos | Enlarged crop | Fix outside Tessel with vector/layout tool if exact typography is needed |
| Object cannot function: wrong handle side, unfastened strap, floating hilt | Object close-up | `mesh_set_vertex`, `mesh_extrude_face`, `character_set_socket` |
| Props with no reason in the scene | Ask what the prop is for | Remove or give it a causal role in the contract |
| Unsupported/stereotyped cultural or period details | Research permitted? Compare to brief only | Remove or replace with brief-supported details |
| Generic "cool" iconography with no narrative anchor | Silhouette read | Tie detail to story beat in `Moment` |

## 7. Motion and animation

| Tell | Check | Repair |
| --- | --- | --- |
| Perfectly linear in-betweens, no weight or ease | `character_inspect_clip` | `character_set_keyframe` with `ease_in`/`ease_out`/`cubic_bezier` |
| All characters move in sync | Multiple `character_sample_pose` | Independent clips via `character_set_clip_layer` |
| Loop snap at wrap point | Turntable gif with clip | Match first/last pose or extend clip |
| Secondary motion everywhere or nowhere | Playback preview | Selective `character_bake_spring_bones` / `character_bake_cloth_wind` |
| Over-smooth 60 fps where style calls for stepped 8/12 fps | Playback | `character_set_clip_stepped_fps` with `bake_stepped` |
| Identical keyframe timing on duplicated props | `scene_inspect`, clip inspection | Stagger via `scene_set_node_keyframe` offsets |

## 8. Workflow-level tells

| Tell | Check | Repair |
| --- | --- | --- |
| `Object_1`, `Mesh_2_copy` names | `scene_inspect` | `scene_rename_node`, `scene_set_node_metadata` extras |
| Identical transforms on repeated nodes | `scene_inspect` | `scene_set_node_transform` |
| Provenance described as purely human-authored | Project notes | State AI-assisted workflow truthfully |
| Example asset or sky example used as the standard | Contract `References` line | Replace with principles from the brief; session-local permission only |
| Decisive assumption invented without asking | Intake notes | Stop and ask before further mutation |

## 9. Sky and atmosphere

Full cause-based rules are in [sky-assets.md](sky-assets.md). Fast tells:

| Tell | Check | Repair |
| --- | --- | --- |
| Generic blue gradient with no source | `luminance_value_check`, `viewport_screenshot` | Rebuild field around stated sun/moon position with `pixel_flood_fill` or `mesh_set_vertex_colors` |
| Identical cloud stamps | `pixel_inspect`, `scene_inspect` | Redraw each mass with `pixel_draw`; vary scale, value, altitude by wind/distance |
| Mirrored clouds or flat horizontal symmetry | Visual read | Disable mirror flags; use radial falloff only around the light source |
| Grey overcast as flat empty fill | Enlarged crop | Add low-contrast horizon glow and distant bands |
| Uniform speckle called "atmosphere" | Enlarged flat region | Remove; use causal haze bands or local `mesh_paint_spot` |
| Cloud drift loop snaps | Playback with `pixel_set_fps` frames | Match first/last offsets or extend the cycle |

## Rule of thumb

A tell is cleared only when you can answer: **"What caused this specific mark, and why is it here instead of everywhere?"** If the answer is "the generator made it," it is not cleared.
