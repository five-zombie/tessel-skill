# Sky Assets — First-Principles Craft Rules

Use this for sky textures, skydomes, cloud layers, backdrops, and atmosphere studies in Tessel.

**Sky example assets are never the standard.** Bundled example assets and any showcase sky asset are not references, calibration, or proof of quality. These rules come from how sky works as a light field, not from copying an example.

Read [ai-failure-modes.md](ai-failure-modes.md) first for duplication and mirroring. This file adds sky-specific causes and checks. Always call MCP `tools/list` before using any tool name below.

## Core principle

A sky is **a light field**, not a blue gradient with scattered cloud stamps. Its appearance follows causes:

- **Time of day:** sun/moon altitude controls color temperature and value range.
- **Weather:** humidity, haze, and cloud cover control contrast and saturation.
- **Altitude / viewpoint:** horizon, zenith, and low angles scatter light differently.
- **Light source position:** the brightest region relates to the sun/moon; radial falloff around that source can be legitimate.
- **Air and distance:** distant clouds are lower contrast, smaller, and often warmer/cooler by scattering.
- **Wind:** cloud bands share a direction; individual parts drift at different rates by distance.
- **Exposure:** the eye/camera adapts; a bright sky can crush foreground detail, but that is a chosen exposure, not random blur.

If a mark cannot be tied to one of these causes, remove it.

## Mode mapping in Tessel

- **Pixel sky texture / backdrop:** `scene_set_mode` with `pixel`, `pixel_create_canvas`, restricted `palette_set_color`, `pixel_flood_fill` for the base field, then deliberate `pixel_draw` / `pixel_draw_line` / `pixel_draw_rect`. Use `pixel_add_frame`, `pixel_set_fps`, and `pixel_set_onion_skin` for cloud drift. Inspect with `pixel_inspect`; export with `pixel_export_sprite_sheet`.
- **Low-poly skydome:** `scene_set_mode` with `lowpoly`, `mesh_create_primitive` (sphere) or `mesh_create_raw`, `mesh_set_vertex_colors` / `mesh_set_material` for the light field, `mesh_paint_spot` for local haze. Inspect with `mesh_inspect`; use `viewport_set_shading_mode` and `viewport_screenshot`.
- **Voxel clouds:** only when the brief wants discrete/blocky cloud volumes. Use `voxel_create_volume` and `voxel_set_voxels` with mirror flags off unless the cloud form is truly bilateral.
- **Character rig:** not needed for a static sky. Animated cloud drift belongs in pixel frames or node transforms, not a biped rig.

## Sky failure modes

| Tell | Cause it should follow | Check | Repair in Tessel |
| --- | --- | --- | --- |
| Generic blue-to-white vertical gradient with no motivated light source | Sun position, time, weather | `viewport_screenshot`, `luminance_value_check` | Rebuild the field around a stated sun/moon position with `pixel_flood_fill` or `mesh_set_vertex_colors` |
| Identical cloud stamps repeated across the frame | Wind field, altitude, distance | `pixel_inspect`, `scene_inspect` for repeated transforms | Redraw each cloud with `pixel_draw`; vary scale, opacity/palette slot, altitude, and direction by cause |
| Clouds mirrored left/right without a reason | Weather has no bilateral requirement | Inspect mirrored regions | Keep `mirror_x` / `mirror_y` / `mirror_z` off; place cloud masses deliberately |
| Perfect horizontal mirror of the whole gradient | Only radial falloff around the light source is motivated | Luminance check | Replace with radial falloff from sun position; keep quiet zones quiet |
| Grey overcast sky treated as flat empty fill | Haze still has value, depth, and cloud structure | Enlarged crop | Add low-contrast layers: horizon glow, distant cloud masses, nearer darker bands |
| Clouds all equally sharp and equally dark | Distance and scattering reduce contrast | Normal-size + enlarged crop | Use fewer palette values for distant clouds; higher local contrast only near the viewer |
| Noise/speckle added as "atmosphere" | Particles follow air layers, not uniform static | Enlarged flat region | Remove; use causal haze bands or local `mesh_paint_spot` / `pixel_draw` |
| Sun glow bloom with no source or wrong direction | Single motivated key | `luminance_value_check`, `scene_set_lighting` | Set source via contract, then restrict emissive/post-process |
| Texture seams on a skydome | UV/pole layout, not horizon physics | `mesh_validate_topology`, close-up at seam | Fix UVs/materials with `mesh_set_face_uvs` / `mesh_set_material`; do not hide with blur |
| Cloud drift loops snap | Wind must continue through the loop | Playback with `pixel_set_fps` frames | Match first/last frame offsets or use a longer cycle |
| Sky style mixed with unrelated medium signals (NPR ink on one side, glossy PBR on the other) | One production grammar | PBR/NPR comparison | Pick one grammar in the contract; rebuild locally rather than polish both |

## Mirror and duplication decisions for sky

- **Permitted symmetry:** radial light falloff around the sun/moon; a manufactured panorama seam if the brief explicitly says so; a deliberate front-facing composition axis only if the scene has a matching axis.
- **Forbidden by default:** mirrored cloud masses, mirrored weather bands, mirrored text/logos, identical repeated cloud stamps, uniform star fields with no density logic.
- **Variation attributes:** scale, value, palette slot, softness/edge density, altitude, and drift speed. Each corresponds to a physical cause.
- **Baseline technique:** a repeated cloud can start as a duplicate, but it is not finished until it has a causal variation. Use `history_undo` if a drift pass breaks the approved field.

## Sky audit add-on

Before export, answer all:

1. What is the light source position, time, and weather? Does every value gradient agree with it?
2. Do cloud repetitions vary by wind, altitude, or distance?
3. Is any mirror radial/source-driven or is it arbitrary flat symmetry?
4. Is the horizon/zenith read correct at the final crop, not only in the editor zoom?
5. Are quiet regions quiet and distant regions lower contrast?
6. If animated, does the loop continue without a snap?
7. Was the result visually inspected, or did the user confirm the three audit scales?

If the answer to any is no, repair locally with the smallest sufficient tool set. Do not regenerate the whole sky after the field is approved unless local repair cannot preserve it.

## Provenance

Record in project notes that the sky is AI-assisted and list the causal decisions (light source, weather, wind, distance). Never present an AI-assisted sky asset as purely human-authored.
