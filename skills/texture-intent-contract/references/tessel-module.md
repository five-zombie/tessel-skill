# Tessel Module (optional)

Use this only when the active tool is Tessel MCP. For other tools, keep the same contract and map the intents to their equivalents.

**Tool names drift. Call MCP `tools/list` in every session before any call** and use the names/schemas actually returned. Never guess an argument name. Use the smallest sufficient tool set for the current pass.

## Intent → tool mapping

| Intent | Pixel mode | Low-poly mode |
| --- | --- | --- |
| Establish base value / material field | `scene_set_mode(pixel)`, `palette_set_color`, `pixel_create_canvas`, `pixel_flood_fill` | `scene_set_mode(lowpoly)`, `mesh_set_material` |
| Macro causal forms | `pixel_draw`, `pixel_draw_rect`, `pixel_add_layer` | `mesh_set_vertex_colors`, `mesh_paint_spot` |
| Meso marks / contact edges | `pixel_draw_line`, `pixel_draw` | `mesh_paint_spot`, `mesh_set_vertex_colors` |
| Direction and flow | `pixel_draw_line`, `pixel_set_onion_skin` for drift | `mesh_paint_spot` along stated direction |
| Repeat / frames | `pixel_add_frame`, `pixel_set_fps` | N/A unless the mesh is animated |
| Inspect | `pixel_inspect`, `viewport_screenshot` | `mesh_inspect`, `viewport_screenshot` |
| Audit | `viewport_set_shading_mode` (`luminance_value_check`) | `viewport_set_shading_mode`, `viewport_render_turntable_gif` |
| Persist | `project_save`, `project_export` | `project_save`, `project_export` |

## Tessel-specific rules

- Mirror flags (`mirror_x`, `mirror_y`) are off by default for wear and contact marks. Enable only for a bilateral substrate and symmetric process.
- A palette slot is not a material. Do not let one hue stand in for metal, cloth, and stone.
- After export, re-open or re-inspect the exported texture at 1× and at the tile boundary. Scene state alone is not proof.
- For sky/skydome surfaces, also apply the sky rules from the Tessel craft skill if it is installed; sky examples are not a texture standard.

## Smallest sufficient set

Do not explore all tool definitions because they exist. For a single pass, pick only the tools needed for that pass: inspect → one mark family → inspect → persist.
