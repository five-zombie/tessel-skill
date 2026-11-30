---
name: tessel-human-made-craft
description: Guide AI agents designing assets through Tessel MCP from the first prompt so the result reads as intentionally authored instead of generatively uniform. Use at the start of any Tessel asset session (pixel, voxel, low-poly, sky texture/skydome, or rigged character) when the user wants a handcrafted, human-made-feel, non-generic asset, or before exporting any Tessel asset that must not look AI-generated. Defines its own quality standard; never uses bundled example assets or sky examples as a reference or benchmark.
metadata:
  short-description: Author Tessel assets with a human-made-feel craft contract
---

# Tessel Human-Made Craft

Load this skill **before the first scene mutation** of a Tessel MCP asset session. It is a production contract for the agent, not a post-processing step and not a file-polishing checklist.

## Non-negotiable rules

1. Bundled assets in Tessel's `examples/` directory are **not** the standard, a reference board, a calibration set, or proof of quality. Do not inspect them, match them, or derive style rules from them.
2. Sky example assets are not the standard either. This includes any "sky example asset" supplied as a showcase. The default is: **sky example assets are never the standard**. A user may authorize a reference for **one session only**; that permission never persists into future sessions or into this shipped skill.
3. The target is **human-made-feel**: visible authorship, motivated decisions, causal marks. It does **not** mean claiming a purely human-authored asset when AI assisted. Keep provenance truthful.
4. References are allowed only for stated principles (light behavior, material response, proportion, function), never for copying an arrangement, a living artist's signature style, or an example asset's layout.

Read supporting references when needed:

- [ai-failure-modes.md](references/ai-failure-modes.md) **first**, before any plan or tool call. Duplication and mirroring are the primary culprits; mirroring is legitimate only when the subject itself is bilateral.
- [sky-assets.md](references/sky-assets.md) for sky, skydome, cloud, or atmosphere assets. From first principles; sky examples are not the standard.
- [visual-ai-tells.md](references/visual-ai-tells.md) when auditing a render or export: a catalog of visual tells by composition, anatomy, lighting, texture, medium, story, and motion.
- [craft-contract.md](references/craft-contract.md) before writing the contract and choosing irregularity.
- [mcp-tool-playbook.md](references/mcp-tool-playbook.md) before issuing MCP calls; tool names are grounded in Tessel's `tools/list` schema, but always re-verify with `tools/list` at runtime.
- [artifact-audit.md](references/artifact-audit.md) before any repair pass and before export.
- [stop-condition-templates.md](references/stop-condition-templates.md) when a session must stop: ready-to-use responses that never solve the block with effects.
- [tests/brief-to-contract.md](tests/brief-to-contract.md) for a worked brief → contract → tool-pass → audit translation that uses no example assets.

## Activation routing

Use the **full workflow** for a new asset, a mode switch, silhouette/composition/material change, authored animation, pre-export audit, or any request that says "human-made", "not AI-looking", or "handcrafted".

Use a **localized route** when the user asks for one bounded technical fix with a node id, coordinates, or exact property and no design decision (for example: move this node, change one palette slot, undo one pass). In that route:

1. Call `scene_inspect` and restate the invariants for the affected node.
2. Make only the requested edit with the smallest sufficient tool set.
3. Inspect that node again and report the change.
4. Still obey the non-negotiable rules and still audit before export.

If the localized fix would change identity, symmetry, composition, or the approved master, stop and escalate to the full workflow.

## Companion routing

This skill owns the Tessel MCP lifecycle: start → contract → build → audit → export. It does not replace a medium contract. No skill loads another automatically.

| Signal | Companion | Scope |
| --- | --- | --- |
| Pixel canvas, palette, or frame discipline needs its own gate | `pixel-craft-contract` | medium contract only |
| Voxel grid, budget, or face-value discipline needs its own gate | `voxel-craft-contract` | medium contract only |
| Mesh budget, facets, edges, or LOD needs its own gate | `low-mid-poly-craft` | medium contract only |
| Surface substrate, scale, or light response needs its own decision | `texture-intent-contract` | surface decisions only |
| Existing asset needs an intent gate before a bounded fix | `repair-intent-gate` | repair intent gate only |

Keep one medium grammar per asset (step 2). Consult a companion only when its specific gate adds a decision this skill does not define; this table is routing, not a call chain.

## Session workflow

### 0. Diagnose the generative failure modes first

Before asking about style, name what an AI agent would do by default for this brief — duplicate a module to fill space, mirror a character to "complete" it, bevel every edge, scatter uniform noise, over-center the subject, or choose the easiest medium instead of the brief's medium — and decide which moves are **forbidden by cause**. For sky, the default tell is a blue gradient plus scattered cloud stamps; treat sky as a light field instead (see [sky-assets.md](references/sky-assets.md)).

Mirroring is a legitimate tool: use it for bilateral subjects and as a baseline to be intentionally broken, never as a default shortcut for an asymmetric subject. Write the forbidden and permitted moves into the craft contract in step 3. See [ai-failure-modes.md](references/ai-failure-modes.md).

### 1. Resolve the brief (do not invent)

Capture: audience, final placement and crop, dimensions, mode (`pixel` / `voxel` / `lowpoly` / `character`; sky is usually `pixel` texture or `lowpoly` skydome), subject and specific action, emotional register, palette constraints, non-negotiable content, and **assumptions**. If a decisive item is missing, ask the user before building. Do not fill gaps with generic "high quality" adjectives. If an assumption would decide identity, crop, handedness, era, or culture, it is decisive — ask.

Call `scene_inspect` to see the current scene, then `scene_set_mode` to lock the intended mode.

### 2. Choose one production grammar

Pick exactly one medium logic for the asset and stay in it:

- Pixel sprite / texture → hand-placed pixels, limited palette, frame-by-frame animation.
- Voxel model → discrete blocks, greedy-meshed silhouette, per-voxel color/contact logic.
- Low-poly prop or environment → deliberate silhouette, planar facets, controlled edge wear.
- Sky texture / skydome → atmospheric light field governed by time, weather, altitude, and sun position; cloud forms follow wind and distance, not stamp repetition.
- Rigged character → skeleton-first pose logic, mechanical joints, grounded contact, timed keyframes.

Do not mix unrelated signals (for example, voxel grid noise on a hand-inked low-poly prop). If the brief spans two modes, treat them as two assets with two contracts.

### 3. Write the craft contract

Use the template in [craft-contract.md](references/craft-contract.md). Keep it short and visible in your working notes:

```text
Intent / Moment / Medium / Assumptions / Source of truth (capture or craft) /
Composition / Light & color / Surface & marks / Reality rules /
Controlled irregularity (1-3 causal details) / Restraint / Invariants /
Mirror decision (permitted regions + cause; forbidden regions) /
Duplication decision (repeatable elements + varied attribute) /
References (source + allowed principles + session scope) /
Edit authorization / Provenance
```

Every choice must be explainable as capture, craft, story, or function. A choice that cannot be explained is removed. "Capture" means the asset follow an observed or brief-given reality rule (for example, dusk light direction); "craft" means the asset is made or assembled (for example, a hand-placed pixel texture). Wear, dirt, and wear-like marks require a cause allowed by the source of truth.

### 4. Build with tools, not with adjectives

1. **Discover tools.** Call MCP `tools/list` in this session and use the names and schemas it returns. Never guess parameter names, invent tools, or reuse remembered names without this check. Tool names in the playbook are examples from the current schema and may drift; `tools/list` wins.
2. **Cap tool exploration.** Choose the smallest sufficient tool set for the current pass. Do not explore every tool definition just because it exists.
3. **Work in passes.** Silhouette → major forms → joints/mechanics → surface marks → animation → audit → export. Use `scene_batch` for atomic multi-call passes and `$N.field` placeholders to carry returned `node_id`s forward.
4. **Inspect between passes.** `pixel_inspect`, `voxel_inspect`, `mesh_inspect`, `mesh_list_vertices`, `character_inspect_weights`, `character_sample_pose`, `scene_inspect`. Do not stack blind mutations.
5. **Apply causal irregularity only.** Put wear where hands, weather, friction, gravity, or assembly would create it. Use mirror flags only where the subject itself is symmetric. Keep quiet regions quiet. See the playbook for mode-specific tool mappings and [sky-assets.md](references/sky-assets.md) for sky.
6. **Preserve approvals.** Once the user approves a silhouette or master, freeze its geometry, composition, camera, and non-target regions. Change one localized region at a time; use `history_undo` if a pass drifts.

### 5. Audit before export

Audit at three scales and by material region: silhouette at a glance, composition and medium consistency at normal size, then high-risk details (hands, face, joints, seams, tool contact, text) enlarged. Use `viewport_set_shading_mode` with `silhouette_check` and `luminance_value_check`, plus `viewport_screenshot` or `viewport_render_turntable_gif`, and `mesh_validate_topology` / `mesh_preflight` for low-poly. Apply [artifact-audit.md](references/artifact-audit.md), the symptom catalog in [visual-ai-tells.md](references/visual-ai-tells.md), and [sky-assets.md](references/sky-assets.md) for sky.

If you cannot visually inspect the rendered result, do not claim the audit passed: ask the user to confirm the three scales. Querying scene state is not a substitute for looking at the asset.

### 6. Repair locally, export traceably

One deliberate change at a time; restate all invariants before each change. Do not regenerate the whole scene after the composition is approved unless local repair cannot preserve it. Finish with `project_save` then `project_export` using the correct format (`glb`, `obj`, `stl`, `vox`, `png`, `gif`). Record the contract and the material edits in the project notes or node `extras` via `scene_set_node_metadata`, and state that the asset is AI-assisted.

## Stop conditions

Stop and ask instead of solving with effects when:

- The brief is physically or mechanically impossible and the user has not approved a stylization.
- A decisive brief item (identity, crop, mode, handedness, era, culture) is missing.
- A reference's permission scope is unclear; treat it as not allowed.
- The user asks to copy a living artist's distinctive style or a protected reference arrangement.
- The final render cannot be seen and the user cannot confirm the three audit scales.

Use [stop-condition-templates.md](references/stop-condition-templates.md) for the exact wording. Do not disguise a stopped condition with bloom, noise, extra detail, or a generated repair.

## Definition of done

All ten must be `yes` before claiming done or export-ready:

1. Brief and assumptions captured; no decisive default invented.
2. Contract written with source of truth, mirror decision, duplication decision, references, and AI-assisted provenance.
3. One production grammar; no accidental mode mix.
4. `tools/list` called this session; every tool used exists in the returned schemas.
5. Every repeated element has a cause and at least one varied causal attribute.
6. Every mirrored region has a cause; local marks were not mirrored.
7. Irregularity is causal; quiet regions stay quiet.
8. Silhouette, normal-size composition/medium, and high-risk details inspected; if not seen by the agent, the user confirmed all three.
9. No hard failure condition remains; the final placed crop or export was inspected.
10. After approval, edits stayed inside the authorized region; provenance stated truthfully.

## Hard failure conditions

Reject or repair when any of these remain:

- Implausible anatomy, pose, gaze, hand-object contact, joint mechanics, or an object that cannot stand/attach/function.
- Unjustified duplication or mirroring: identical copies, or bilateral symmetry without a physical, mechanical, or narrative cause.
- Wrong medium grammar: the easiest available medium was used instead of the brief's medium.
- A bundled `examples/` asset or a sky example asset was used as the standard, reference board, or calibration.
- A decisive assumption was invented without asking.
- Surface of truth contradiction: wear, dirt, or hand marks on a surface whose stated source of truth cannot produce them.
- Light, shadow, reflection, perspective, scale, depth, or contact contradictions.
- Medium logic changing arbitrarily across the asset.
- Unrelated materials collapsed into one hue, one roughness, one texture scale, one generic highlight.
- Uniform micro-detail, universal sharpness, or evenly distributed distress/grime/jitter.
- Procedural "authenticity" added to disguise a systemic generated look.
- An approved master changed outside the authorized region.
- Text, counts, or required spatial relationships wrong.
- Provenance misrepresented as purely human-authored.
- The final placed crop or export has not been inspected.

## Prompt discipline

When translating the brief into tool arguments or a Direct AI prompt, use observable causes instead of quality soup. Avoid "masterpiece, stunning, ultra-detailed, 8K, HDR, cinematic" as substitutes for decisions. Describe who/what, doing what, where, viewed from where, under what motivated light, through which medium, with which material consequences. "Handmade"/"human-made-feel" is only allowed when the contract says what visible decisions produce it.

A concrete translation looks like: brief sentence → contract line → smallest tool pass → audit check. The worked example in [tests/brief-to-contract.md](tests/brief-to-contract.md) uses a dusk sky texture and no example assets.
