---
name: voxel-craft-contract
description: Guide AI agents authoring voxel art that stays voxel art. Use for props, characters, structures, and dioramas when the user asks for voxel art, a grid build, Minecraft-style blocks, or a specific voxel budget. Requires grid resolution, voxel budget, target screen size, silhouette signature, edge policy, face value rule, and palette count before the first voxel. Tool-agnostic. Example builds are never the standard.
metadata:
  short-description: Make voxel builds read as solid volumes inside an explicit budget
---

# Voxel Craft Contract

Load this skill **before the first voxel is placed**. Voxel art is a grid volume, not scattered cubes. The target is intentional structure at the intended viewing size.

## Non-negotiable rules

1. Declare **grid resolution and voxel budget** before building. A voxel build without a count is a pile, not a contract.
2. Declare **target screen size, silhouette signature, edge policy, face value rule, and palette count** before building.
3. Every voxel sits on the grid. No sub-voxel detail, no offset cubes, no free-floating marks.
4. Volume comes first. Interior voxels that cannot be seen are removed, not left as hidden mass.
5. Silhouette and face-value hierarchy carry the read. Random scatter is not detail.
6. Face shading follows the declared rule. Per-face brightness chosen after the fact is a failure.
7. Every mirrored patch or repeated block needs a cause. Break symmetry at causal points.
8. Example builds, showcase models, and reference screenshots are **not** the standard. A user may authorize principles for **one session only**; permission never persists.
9. Target is a **human-made-feel build**. Keep provenance truthful: AI-assisted, not purely human-authored.

Read supporting references as needed:

- [volume-and-budget.md](references/volume-and-budget.md) **first**, before any plan or edit. Solid volume, hidden mass, and budget priority.
- [grid-and-chamfer.md](references/grid-and-chamfer.md) for grid resolution, stair-step versus chamfer, and sub-voxel limits.
- [face-value-and-palette.md](references/face-value-and-palette.md) for face value rule, palette count, and ramp discipline.
- [voxel-tells.md](references/voxel-tells.md) when auditing: scatter, hidden mass, symmetry, and shading failures.
- [voxel-audit-scorecard.md](references/voxel-audit-scorecard.md) before export.
- [voxel-to-poly.md](references/voxel-to-poly.md) when the build will be converted to a mesh.
- [stop-condition-templates.md](references/stop-condition-templates.md) when a session must stop.
- [tests/prop.md](tests/prop.md) for a worked brief → contract → pass → audit example.

## Activation routing

Use the **full workflow** for a new build, a grid or budget change, an edge-policy change, a face-value change, or any request like "voxel art", "block build", "Minecraft-style", or "under 400 voxels".

Use a **localized route** for one bounded technical fix with an exact voxel coordinate and no design decision (for example: remove one hidden interior voxel, fix one wrong face value, move one cube to the grid). In that route:

1. Inspect the current build and restate invariants for that region.
2. Make only the requested edit with the smallest sufficient tool set.
3. Re-inspect that region at target size and in rotation.
4. Still obey non-negotiable rules and audit before export.

Escalate to full workflow if silhouette, volume, grid resolution, face value rule, palette, or an approved master would change.

## Companion routing

| Signal | Companion | Scope |
| --- | --- | --- |
| Build will be converted to a polygon mesh | `voxel-to-poly.md` in this skill, then `low-mid-poly-craft` | mesh craft only |
| Surface material intent needs a separate decision | `texture-intent-contract` | surface decisions only |
| User asks to polish or fix an existing build | `repair-intent-gate` | repair intent gate only |
| Full asset audit across craft domains | `tessel-human-made-craft` | audit only |

No skill depends on another. Do not load a companion for a bounded voxel-level fix this skill already covers.

## Step 0 — diagnose before building

| AI default | Decision | Cause test |
| --- | --- | --- |
| Scattered cubes with no solid volume | Forbidden | Volume must be connected and intentional |
| Hidden interior voxels left in place | Forbidden | Remove mass that cannot be seen |
| Uniform cube stack | Forbidden | Silhouette must have a signature |
| Random scatter called detail | Forbidden | Scatter needs structural cause |
| Mirrored patch without cause | Forbidden | Symmetry must be caused |
| Sub-voxel detail | Forbidden | The grid is the medium |
| Per-face brightness chosen after the fact | Forbidden | Face value rule is declared first |
| Anti-aliased or blended face colors | Forbidden | Faces use declared palette steps |
| Chamfer on every edge | Forbidden | Edge policy is declared, not automatic |
| Detail only visible when zoomed | Forbidden | Target size decides detail |

## Required intake

Ask only these seven questions. First extract every answer already present in the user's brief; do not re-ask answered items. Ask only the decisive unknowns still missing. If an answer would change identity, scale, grid, palette, or the approved look, **ask instead of guessing**. Record non-decisive guesses in `Assumptions`.

1. What is the grid resolution (voxel size in world units)?
2. What is the hard voxel budget, and what is it for?
3. What is the target screen size or camera distance?
4. What silhouette signature must read instantly?
5. What edge policy fits: stair-step or chamfer?
6. What face value rule fits: directional light, uniform, or palette rank?
7. What palette count is allowed, and what repeats or is unique?

## Contract template

```text
Intent
Medium: voxel art
Grid resolution: <voxel size>
Voxel budget: <count>
Target screen size: <px>
Silhouette signature
Edge policy: stair-step / chamfer
Face value rule: directional light / uniform / palette rank
Palette count: <N>
Mirror decision
Duplication decision
Assumptions
Invariants
Edit authorization
Provenance: AI-assisted
```

Resolve `scripts/check_voxel_contract.py` relative to this `SKILL.md`'s directory, not the user's project root, then run `python3 <skill-dir>/scripts/check_voxel_contract.py <contract>` before the first voxel. If shell execution is unavailable, verify every required contract field manually against the template and say so explicitly; never claim the script ran. A failed contract gate means no building and no piece-meal fixes.

## Tool discipline

Verify tool names and schemas in the active session before use. Never rely on remembered argument names. Use the smallest sufficient tool set per pass.

## Build order

One deliberate pass at a time; inspect between passes:

1. Volume and mass — block the solid form at target size, no small detail.
2. Silhouette signature — authored turn, notch, overhang, and grounding.
3. Budget allocation — spend on silhouette and contact zones; strip hidden interior voxels.
4. Edge policy — apply stair-step or chamfer only where declared.
5. Face value — assign values by the declared rule, not by taste after the fact.
6. Palette audit — remove off-palette values and ramp drift.
7. Rotation and audit — check at target size in rotation, then score the audit.

Never regenerate the whole build for a localized drift; undo the pass and restate invariants.

## Audit and stop

Audit at three levels: **target-size read**, **rotation read**, and **grid + voxel budget**. If the render cannot be seen and the user has not confirmed, the audit item is `no`.

Score the audit before export:

```text
## Audit score

Target-size read: <0-100>
Target-size read evidence: <one concrete observation>
Rotation read: <0-100>
Rotation read evidence: <one concrete observation>
Grid + voxel budget: <0-100>
Grid + voxel budget evidence: <one concrete observation>
Verification: seen / user-confirmed / none
```

Pass requires overall 80 or above, no level below 60, verification of `seen` or `user-confirmed`, and one concrete evidence line per level. Run `python3 <skill-dir>/scripts/score_voxel_audit.py <audit-report>` with the same skill-relative path resolution. If shell execution is unavailable, apply the same gate by hand and state that it was checked manually; never claim the script ran. A failed score means no export.

Use [stop-condition-templates.md](references/stop-condition-templates.md) when the brief is incoherent, grid or budget is missing, the render is invisible, a living-artist style is requested, or a localized fix escalates into a design change.

## Definition of done

All ten must be `yes`:

1. Contract exists and predates every voxel mutation.
2. Seven intake questions answered; decisive unknowns were asked, not guessed.
3. Grid resolution and voxel budget declared, then checked.
4. Target screen size and silhouette signature declared, then checked.
5. Volume is solid and intentional; hidden interior voxels removed.
6. Edge policy and face value rule applied as declared.
7. Palette count respected; no off-palette color or ramp drift.
8. Mirror and duplication decisions are causal.
9. Audit scorecard passed: overall 80+, no level below 60, verification recorded.
10. Provenance states AI-assisted; no example build was used as a standard.

## Hard failures

- Grid resolution or voxel budget missing or exceeded without approval.
- Sub-voxel detail or offset cubes.
- Hidden interior voxels left in place.
- Scatter used as detail without structural cause.
- Per-face brightness chosen after the fact.
- Chamfer or outline applied by default rather than by declared policy.
- Off-palette color or ramp drift.
- Export without a passing audit scorecard.
- Final render never seen or user-confirmed.

## Prompt discipline

Bad: `"voxel castle, detailed, realistic, lots of blocks"`.

Good: `"Voxel watchtower, 1-unit grid, 400 voxels max, readable at 80 px. Solid core, no hidden interior blocks. Stair-step edges only; no chamfer. Face value by directional light from upper left. Fixed 6-color palette. Flag on the left turret only, no mirrored banner."`

Translate vague adjectives into **grid + budget + target size + silhouette + edge + face-value rules** before executing.
