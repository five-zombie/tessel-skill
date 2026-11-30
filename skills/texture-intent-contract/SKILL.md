---
name: texture-intent-contract
description: Guide AI agents before any texture, material, or surface-authoring pass so texture is caused by substrate, history, scale, and light response instead of noise. Use when a user asks for texturing, materials, surface detail, albedo/roughness/normal maps, tiling sets, or a less AI-looking surface. Tool-agnostic, with an optional Tessel MCP module. Never uses example textures or showcase assets as a standard.
metadata:
  short-description: Decide material intent and texture scale before authoring any texture
---

# Texture Intent Contract

Load this skill **before the first texture, material, or surface-mark mutation**. It is a decision contract for the agent, not a noise pass and not a post-processing checklist.

## Non-negotiable rules

1. No texture mark before the contract. If a surface already has marks, diagnose them before adding more.
2. Texture is **caused**, not applied. Every mark must answer: what substrate, what process, what contact, what time, what light made this?
3. Declare **scale first**: world units per texel/mark and the intended viewing distances. A mark without scale is not a mark, it is decoration.
4. Assign a **source of truth per region**: `capture` (observed behavior reduced to principles), `craft` (hand-authored at causal points), or `procedural` (repetition allowed only because the process repeats).
5. Quiet regions are deliberate. If nothing caused a mark, the surface stays quiet.
6. Example textures, showcase surfaces, and "example texture" assets are **not** the standard, reference board, or calibration set. Default: **example textures are never the standard**. A user may authorize principles for **one session only**; permission never persists.
7. Target is a **human-made-feel surface**: motivated, authored decisions. Never claim a purely human-authored provenance for AI-assisted work.
8. Texture never rescues a broken silhouette or wrong material. Stop and fix the cause instead of adding detail.

Read supporting references as needed:

- [material-logic.md](references/material-logic.md) **first**, before any plan or mark. Substrate, process, history, and source of truth.
- [scale-and-tiling.md](references/scale-and-tiling.md) whenever size, repeat, seam, UV flow, or mirror decisions appear.
- [light-response.md](references/light-response.md) before touching albedo, roughness, normal, or emissive.
- [texture-tells.md](references/texture-tells.md) when auditing a surface or export: symptoms by scale, wear, tiling, light, and workflow.
- [texture-audit.md](references/texture-audit.md) before any repair pass and before export.
- [stop-condition-templates.md](references/stop-condition-templates.md) when a session must stop.
- [tessel-module.md](references/tessel-module.md) only if the active tool is Tessel MCP. Other tools do not need it.
- [tests/metal-prop.md](tests/metal-prop.md) for a worked brief → contract → pass → audit example.

## Activation routing

Use the **full workflow** for a new texture/material, a texture rework, a tiling set, a material mismatch, or any request like "less AI-looking surface".

Use a **localized route** when the user asks for one bounded technical fix with an exact region, coordinate, or property and no design decision (for example: fix one seam, change one texel density, remove one decal). In that route:

1. Inspect the current surface and restate invariants for that region.
2. Make only the requested edit using the smallest sufficient tool set.
3. Inspect that region again and report the change.
4. Still obey non-negotiable rules and still audit before export.

Escalate to the full workflow if substrate, scale, history, symmetry, or an approved master would change.

## Companion routing

Consult another skill only when the request crosses that skill's boundary. No skill depends on another.

| Signal | Companion | Scope |
| --- | --- | --- |
| Mesh form, budget, facets, or edges must be decided | `low-mid-poly-craft` | form decisions only |
| Voxel grid, volume, or face value must be decided | `voxel-craft-contract` | volume decisions only |
| Sprite grid or palette discipline must be decided | `pixel-craft-contract` | grid decisions only |
| Full asset audit before export, across craft domains | `tessel-human-made-craft` | audit only |
| User asks to polish or fix an existing surface | `repair-intent-gate` | repair intent gate only |

Do not consult a companion for a bounded surface fix this skill already covers.

## Step 0 — diagnose before designing

Name the likely AI defaults, then mark each permitted or forbidden by cause:

| AI default | Decision | Cause test |
| --- | --- | --- |
| Uniform noise over the whole surface | Forbidden | No single process covers every region equally |
| Same roughness/highlight on every material | Forbidden | Materials respond differently |
| Wear scattered randomly | Forbidden | Wear follows contact, friction, water, heat, or age |
| Dirt in recesses only, always | Contextual | Valid for dust/oxide; wrong for handled convex edges |
| Mirrored marks or symmetric grime | Forbidden unless the object is bilateral | Symmetry must be caused, not convenient |
| Repeating tile with no scale budget | Forbidden | Repeat is visible when scale is undeclared |
| Baked shadow inside albedo | Forbidden | Light belongs in light response |
| Texture used to hide a weak silhouette | Stop | Fix the form or escalate |
| Fine detail at 400% that vanishes at 1:1 | Forbidden | Detail must survive the intended viewing distance |
| "Reference texture" copied as the look | Forbidden | Principles only, session-local |

## Required intake

Ask only these six questions. First extract every answer already present in the user's brief; do not re-ask answered items. Ask only the decisive unknowns still missing. If an answer would change identity, era, culture, size, or material, **ask instead of guessing**. Record non-decisive guesses in `Assumptions`.

1. What is it made of, and how was it made?
2. What happened to it — contact, weather, age, repair?
3. What is the world scale, and from what distance is it read?
4. How should it respond to light — matte, polished, emissive, translucent?
5. What repeats, what flows in a direction, and what must be unique?
6. Which regions must stay completely quiet?

## Contract template

```text
Intent / Moment
Substrate and process
History (contact, weather, age, repair)
Scale (units per texel/mark; 1x and 4x viewing distances)
Light response (albedo / roughness / normal / emissive)
Tiling and flow (repeat budget, seam rule, direction)
Regions matrix (region | substrate | source of truth | allowed marks | quiet)
Assumptions (non-decisive only)
Source of truth: capture / craft / procedural, per region
Mirror decision
Duplication decision
References: source | allowed principles | forbidden | scope: session-only
Invariants
Edit authorization
Provenance: AI-assisted
```

## Tool discipline

Verify tool names and schemas in the active session before use (`tools/list` for MCP tools). Never rely on remembered argument names. Use the smallest sufficient tool set for the current pass. The optional [tessel-module.md](references/tessel-module.md) maps intent to Tessel tools; ignore it for other tools.

## Build order

One deliberate pass at a time; inspect between passes:

1. Base value and material separation — no micro detail yet.
2. Large causal forms — wear zones, oxide fields, weave direction.
3. Medium marks — only where the history matrix allows them.
4. Local contact marks — edges, grips, seams, fasteners.
5. Light response — albedo, roughness, normal, emissive as separate decisions.
6. Seam and read pass — check tile boundary and 1:1 legibility.

Never regenerate the whole surface for a localized drift; undo the pass and re-state invariants.

## Audit and stop

Audit at three distances: **1× read**, **4× craft**, and **tile boundary**. Check per region, not per canvas. Use [texture-audit.md](references/texture-audit.md). If you cannot see the render and the user has not confirmed all three distances, the audit item is `no`.

Use [stop-condition-templates.md](references/stop-condition-templates.md) for exact wording when the brief is incoherent, a decisive item is missing, reference permission is unclear, the render is invisible, a living-artist style is requested, or a localized fix escalates into a design change. Do not hide a stopped condition with bloom, noise, or more detail.

## Definition of done

All ten must be `yes`:

1. Contract exists and predates every texture mutation.
2. Six intake questions answered; decisive unknowns were asked, not guessed.
3. Substrate and process named per region.
4. Source of truth assigned per region.
5. Scale declared in world units and checked at 1× and 4×.
6. Every mark answers a cause; quiet regions stayed quiet.
7. Repeat, seam, and mirror decisions are explicit and causal.
8. Albedo, roughness, normal, and emissive are separate decisions with no baked light.
9. Three-distance audit passed and region matrix rechecked after export.
10. Provenance states AI-assisted; no example or showcase texture was used as a standard.

## Hard failures

- A mark exists with no cause.
- A decisive assumption was invented without asking.
- Example textures or example texture were used as standard, calibration, or proof.
- Albedo contains lighting.
- Texture compensates for form, anatomy, or material mismatch.
- Final render was never seen or user-confirmed.

## Prompt discipline

Bad: `"weathered metal texture, lots of detail, realistic"`.

Good: `"Brass latch. Hand-polished at the thumb contact edge; oxide only in recessed corners and under the screw heads. 0.5 mm per texel, readable at 1×, no detail that only appears at 400%. Roughness low at contact, high in recesses. No global noise, no baked shadow."`

Translate vague adjectives into substrate + cause + scale + response before executing.
