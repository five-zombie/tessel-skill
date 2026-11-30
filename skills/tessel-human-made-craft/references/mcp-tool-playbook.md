# Tessel MCP Tool Playbook

Tool names below are grounded in Tessel's current `tool_definitions()` (`scene`, `voxel`, `pixel`, `mesh`, `character`, `project` modules) but **version drift is expected**. **Call MCP `tools/list` in every session before any tool call** and use the names and schemas it actually returns; never guess an argument name, invent a tool, or reuse a remembered name without this check. Use `scene_batch` with `$N.field` placeholders for atomic multi-call passes. Choose the **smallest sufficient tool set for the current pass**; do not explore all tool definitions because they exist.

## Session spine

For a bounded technical fix with an existing id/coordinate and no design decision, use the localized route: `scene_inspect` → restate invariants for that node → smallest edit → inspect that node. Escalate to the full spine if identity, symmetry, composition, or an approved master would change.

1. `scene_inspect` → ground current nodes and palette.
2. `scene_set_mode` with `pixel` / `voxel` / `lowpoly` / `character`.
3. `palette_set_color` for a restricted, material-logical palette.
4. Build by passes; inspect after each pass.
5. Audit with `viewport_set_shading_mode` (`silhouette_check`, `luminance_value_check`), `viewport_screenshot`, `viewport_render_turntable_gif`, `mesh_validate_topology`, `mesh_preflight`.
6. `project_save`, then `project_export` with the correct format.

## Pixel

- Base: `pixel_create_canvas`, `pixel_add_layer`, `pixel_add_frame`, `pixel_set_fps`, `pixel_set_onion_skin`.
- Marks: `pixel_draw`, `pixel_draw_line`, `pixel_draw_rect`, `pixel_flood_fill`.
- Inspect/export: `pixel_inspect`, `pixel_export_sprite_sheet`, `pixel_convert_to_voxel`.
- **Mirror rule:** `mirror_x` / `mirror_y` in `pixel_draw` / `pixel_draw_line` / `pixel_draw_rect` only for front-facing bilateral subjects. For a profile or asymmetric pose, draw both sides deliberately. Do not scatter single-pixel noise as "texture."
- **Duplication rule:** frames are not duplicates — each frame is a new pose beat. Use onion skin to keep anchors aligned, not to trace identical silhouettes.

## Sky texture / skydome

Use [sky-assets.md](sky-assets.md) for the craft rules; sky examples are not the standard. Verify names with `tools/list` first.

- Pixel sky: `scene_set_mode` (`pixel`), `palette_set_color`, `pixel_create_canvas`, `pixel_flood_fill`, `pixel_draw` / `pixel_draw_line` / `pixel_draw_rect`, `pixel_inspect`, `pixel_export_sprite_sheet`.
- Low-poly skydome: `scene_set_mode` (`lowpoly`), `mesh_create_primitive` / `mesh_create_raw`, `mesh_set_vertex_colors`, `mesh_set_material`, `mesh_paint_spot`, `mesh_inspect`.
- Drift frames: `pixel_add_frame`, `pixel_set_onion_skin`, `pixel_set_fps`; inspect every frame.
- Audit: `viewport_set_shading_mode` (`luminance_value_check`), `viewport_screenshot`. Silhouette check is secondary for sky; the value field is primary.
- **Mirror rule:** no arbitrary `mirror_x` / `mirror_y` on clouds. Radial falloff around the stated sun/moon is allowed; flat bilateral weather is not.
- **Duplication rule:** cloud bands may repeat only with varied scale, value, edge density, and drift speed caused by wind/altitude/distance.

## Voxel

- Base: `voxel_create_volume`, `voxel_fill_box`, `voxel_fill_ellipsoid`, `voxel_set_voxels`.
- Inspect/convert: `voxel_inspect`, `voxel_convert_to_lowpoly`, `voxel_import`.
- **Mirror rule:** `mirror_x` / `mirror_y` / `mirror_z` are for bilateral architecture or objects. Turn them off for organic subjects, one-sided props, or damage. Chip or dent at the contact side with `voxel_set_voxels`.
- **Duplication rule:** repeated blocks need hierarchy; vary spacing/scale/material per functional group rather than filling a grid uniformly.

## Low-poly

- Silhouette: `mesh_create_primitive`, `mesh_create_terrain`, `mesh_create_lathe`, `mesh_create_loft`, `mesh_create_extruded_polygon`, `mesh_create_curve_tube`, `mesh_create_raw`.
- Topology: `mesh_inspect`, `mesh_list_vertices`, `mesh_set_vertex`, `mesh_set_vertices`, `mesh_move_vertices`, `mesh_translate_face`, `mesh_extrude_face`, `mesh_inset_face`, `mesh_subdivide_face`, `mesh_weld_vertices`, `mesh_cleanup`.
- Form: `mesh_sculpt_stroke` (smooth/inflate/grab/crease), `mesh_taper`, `mesh_bend`, `mesh_mirror`, `mesh_apply_transform`, `mesh_bevel`, `mesh_smooth_subdivide`, `mesh_decimate`, `mesh_add_modifier`.
- Surface: `mesh_fill_smart_material`, `mesh_bake_maps`, `mesh_layer_add`, `mesh_paint_spot`, `mesh_paint_line`, `mesh_paint_rect`, `mesh_set_face_material`, `mesh_set_material`, `mesh_load_texture`, `mesh_load_normal_map`.
- NPR: `mesh_set_vertex_colors`, `mesh_set_crease_edges`, `mesh_set_proxy_normals`, `mesh_set_npr_slot`, `viewport_set_shading_mode`.
- QA: `mesh_validate_topology`, `mesh_preflight`, `scene_set_node_metadata`.
- **Mirror rule:** call `mesh_apply_transform` before `mesh_mirror` when true world-space symmetry is intended; then `mesh_weld_vertices` to remove center seams. After mirroring, break symmetry at causal points with `mesh_sculpt_stroke`, `mesh_set_vertex`, or `mesh_paint_spot`. Do not mirror wear, ink weight, or text.
- **Duplication rule:** `scene_duplicate_node` is a rough start only. Vary the copy with `scene_set_node_transform`, `mesh_set_face_material`, and localized paint.

## Character / animation

- Rig: `character_apply_biped_rig`, `character_add_bone`, `character_bind_node`, `character_set_node_bone_mask`, `character_set_node_skinned`, `character_inspect_weights`, `character_list_bones`.
- Pose: `character_set_bone_pose` (use `dry_run=true`), `character_solve_ik`, `character_solve_chain_ik`, `character_stick_gizmo_pose`, `character_set_bone_scale`, `character_set_bone_properties`, `character_set_constraint`, `character_set_socket`.
- Timing: `character_create_clip`, `character_set_keyframe`, `character_snapshot_pose_to_keyframe`, `character_set_clip_stepped_fps`, `character_inspect_clip`, `character_sample_pose`, `character_set_playback_time`.
- Grounding/contact: `character_clamp_to_floor`, `character_clamp_clip_to_floor`, `character_add_event`, `character_set_parent_switch_keyframe`, `character_set_visibility_keyframe`.
- Cloth/secondary: `character_create_bone_grid`, `character_bake_cloth_wind`, `character_bake_spring_bones`, `character_pose_preset`.
- **Mirror rule:** `character_pose_preset` mirror is only for symmetric idle/pose variants. For a one-sided action (sword draw, carrying, wound), author each side with `character_set_bone_pose` and IK. Check both sides in `character_inspect_clip` and `character_sample_pose`.
- **Duplication rule:** do not clone another character's keyframes as the final performance. `character_set_clip_layer` can share a base clip only when the story says they move together.

## Camera and export

- `scene_set_lighting`, `scene_set_lookdev`, `scene_set_post_process`, `camera_set_pose`, `camera_preset`, `viewport_set_preview`.
- `project_export` formats: `glb` / `obj` / `stl` (3D), `vox` (voxel), `png` / `gif` (pixel canvas only; use `viewport_screenshot` / `viewport_render_turntable_gif` for 3D).
- `history_undo` / `history_redo` are available for every pass; use them instead of regenerating a scene.
