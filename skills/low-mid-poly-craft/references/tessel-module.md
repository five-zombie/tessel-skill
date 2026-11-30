# Tessel Module (optional)

Use only when the active tool is Tessel MCP. Other tools keep the same contract and map the intents to their equivalents.

**Tool names drift. Call MCP `tools/list` in every session before any call** and use the names/schemas actually returned. Never guess an argument name. Use the smallest sufficient tool set for the current pass.

## Intent → tool mapping

| Intent | Tessel tool family |
| --- | --- |
| Ground current nodes and mode | `scene_inspect`, `scene_set_mode(lowpoly)` |
| Block out masses | `mesh_create_primitive`, `mesh_create_raw`, `mesh_set_vertex` |
| Author facets / silhouette | `mesh_set_vertex`, `mesh_extrude_face`, `mesh_inset_face` |
| Edge strategy | `mesh_set_material`, `mesh_set_vertex_colors`, smooth/hard settings exposed by the active schema |
| Local wear color | `mesh_paint_spot` |
| Restrict response | `palette_set_color`, `mesh_set_material` |
| Inspect | `mesh_inspect`, `mesh_validate_topology`, `mesh_preflight` |
| Visual audit | `viewport_set_shading_mode`, `viewport_screenshot`, `viewport_render_turntable_gif` |
| Persist | `project_save`, `project_export(glb)` |

## Tessel-specific rules

- Confirm the exact smooth/hard edge parameter from `tools/list`; do not assume a name.
- `mesh_validate_topology` and `mesh_preflight` are part of the audit, not optional polish.
- Use `scene_batch` only when the batch is atomic and placeholders are verified against the active schema.
- After export, re-inspect the exported glb visually. Scene state alone is not a render check.
- For skydomes, keep the sky light-field rules from the Tessel craft skill if installed; sky examples are not a low-poly standard.

## Smallest sufficient set

For one pass: inspect → one form/facet change → inspect → topology check. Do not explore all tool definitions because they exist.
