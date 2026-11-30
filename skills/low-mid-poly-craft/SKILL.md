---
name: low-mid-poly-craft
description: Guide AI agents authoring low-poly 3D assets that read as mid-poly: intentional silhouette, deliberate facet hierarchy, and controlled edge shading while staying inside an explicit polygon budget. Use for low-poly props, game-ready meshes, stylized characters, and skydomes when the user wants "low-mid", "mid feel but low poly", or a non-generic stylized mesh. Tool-agnostic with an optional Tessel MCP module. Never uses example assets as a standard.
metadata:
  short-description: Make low-poly meshes read as mid-poly without spending extra polygons
---

# Low-Mid Poly Craft

Load this skill **before the first mesh mutation**. The target is **low-mid poly**: the *budget* is low, the *read* is mid. It is not crude faceted shapes, and not a smoothed blob pretending to be detailed.

## Non-negotiable rules

1. Declare the **triangle/quad budget and target screen size before modeling**. "Low poly" without a number is a vibe, not a constraint.
2. Mid feel comes from **proportion, silhouette signature, facet placement, and edge strategy** — not from triangle count, random jitter, or texture.
3. Spend polygons where the eye reads: silhouette, contact joints, expressive zones, terminal edges. Keep flat/hidden areas planar and cheap.
4. Use **hard edges at true creases** and smooth edges where form is continuous. Uniform flat shading reads crude; uniform smoothing reads amateur.
5. Every repeated module or mirrored side needs a cause. Mirror only for genuinely bilateral subjects; otherwise break it at causal points.
6. No random vertex displacement. Irregularity must come from structure, wear, or material — not noise.
7. Texture, emissive, or bloom never rescues a weak silhouette. Fix the form or stop.
8. Example meshes, showcase props, and "example low-poly" assets are **not** the standard. Default: **example low-poly assets are never the standard**. A user may authorize principles for **one session only**; permission never persists.
9. Target is a **human-made-feel mesh**. Keep provenance truthful: AI-assisted, not purely human-authored.

Read supporting references as needed:

- [perceived-density.md](references/perceived-density.md) **first**, before any plan or edit. Budget allocation and screen-space priority.
- [silhouette-and-proportion.md](references/silhouette-and-proportion.md) for mass, signature, groundedness, and authored asymmetry.
- [facet-and-edge-strategy.md](references/facet-and-edge-strategy.md) for facet hierarchy, planar regions, bevels, and hard/soft edges.
- [edge-map-template.md](references/edge-map-template.md) to turn edge strategy into an auditable per-region table.
- [joint-patterns.md](references/joint-patterns.md) before building any hinge, dial, elbow, arch corner, or cloth contact.
- [topology-budget.md](references/topology-budget.md) for quads, tris, poles, n-gons, and deformation zones.
- [material-and-shading.md](references/material-and-shading.md) for material count, vertex colors, and normal strategy.
- [platform-and-lod.md](references/platform-and-lod.md) when the mesh is engine-bound or uses LODs.
- [lowpoly-tells.md](references/lowpoly-tells.md) when auditing: symptoms by silhouette, facets, topology, shading, and workflow.
- [lowpoly-audit.md](references/lowpoly-audit.md) before repair passes and before export.
- [audit-scorecard.md](references/audit-scorecard.md) to score the three audit levels before export.
- [repair-playbook.md](references/repair-playbook.md) when a specific failure appears: exact next pass, not a guess.
- [stop-condition-templates.md](references/stop-condition-templates.md) when a session must stop.
- [tessel-module.md](references/tessel-module.md) only if the active tool is Tessel MCP.
- [tests/camera-prop.md](tests/camera-prop.md) for a worked brief → contract → pass → audit example.

## Activation routing

Use the **full workflow** for a new mesh, a silhouette/proportion change, a budget change, a shading strategy change, or any request like "low-mid", "mid feel but low poly", "make it less crude".

Use a **localized route** for one bounded technical fix with an exact node/face/coordinate and no design decision (for example: remove one n-gon, fix one flipped face, lower one segment count). In that route:

1. Inspect the current mesh and restate invariants for that region.
2. Make only the requested edit with the smallest sufficient tool set.
3. Re-inspect that region and report the change.
4. Still obey non-negotiable rules, recheck budget, and audit before export.

Escalate to full workflow if silhouette, proportion, symmetry, material identity, or an approved master would change.

## Companion routing

Pair this skill with another only when the request crosses that skill's boundary. No skill depends on another.

| Signal | Companion | Scope |
| --- | --- | --- |
| Material response, substrate, process, or vertex-color intent | `texture-intent-contract` | surface decisions only |
| Full asset audit before export, across craft domains | `tessel-human-made-craft` | audit only |
| User asks to polish, clean up, or fix an existing mesh | `repair-intent-gate` | repair intent gate only |
| Tessel tool names or schemas are needed | `tessel-module.md` in this skill | tool mapping only |

Do not load a companion for a bounded technical fix that this skill already covers.

## Step 0 — diagnose before modeling

| AI default | Decision | Cause test |
| --- | --- | --- |
| Icosphere / cube stack with uniform facets | Forbidden | Facets must follow form, not the primitive |
| Bevel on every edge | Forbidden | Bevel only true contact or catch-light edges |
| All faces flat-shaded | Forbidden | Reads crude; continuous form needs smooth |
| All faces smooth-shaded | Forbidden | Reads blobby; creases need hard edges |
| Random vertex jitter to look "handmade" | Forbidden | Noise is not structure |
| Budget spread evenly over the whole mesh | Forbidden | Spend where the eye reads |
| Detailed texture hiding a weak silhouette | Stop | Fix form |
| Mirrored details on a one-handed object | Forbidden | Symmetry must be caused |
| Identical repeated modules | Forbidden unless manufactured | Repeat needs hierarchy and local variation |
| N-gons or poles on the silhouette | Forbidden | Topology must survive close inspection |
| Over-centering / floating object | Forbidden | Grounding is a mid-poly tell |

## Required intake

Ask only these six questions. First extract every answer already present in the user's brief; do not re-ask answered items. Ask only the decisive unknowns still missing. If an answer would change identity, scale, handedness, or the approved look, **ask instead of guessing**. Record non-decisive guesses in `Assumptions`.

1. What is the target screen size or camera distance?
2. What is the hard triangle/quad budget, and what is it for (game, print, sky, hero)?
3. What silhouette signature must read instantly?
4. Which regions need sharp creases and which must stay smooth?
5. How many materials, and what are their distinct responses?
6. What repeats, what is unique, and which side is handed?

## Contract template

```text
Intent / Moment
Medium: low-mid poly, <N> triangles max
Budget allocation: <region> <n> / <region> <n> / ... / hidden <n>
Target screen size: <N> px (camera distance)
Silhouette signature
Facet hierarchy (macro planes / meso turns / micro implied)
Edge strategy (hard / smooth per region)
Material count and response
Topology rules (quads, tris, poles, n-gons, deformation zones)
Assumptions (non-decisive only)
Source of truth: capture / craft per region
Mirror decision
Duplication decision
References: source | allowed principles | forbidden | scope: session-only
Invariants
Edit authorization
Provenance: AI-assisted
```

Then fill the edge map table from [edge-map-template.md](references/edge-map-template.md):

```text
## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
```

Resolve `scripts/check_contract.py` relative to this `SKILL.md`'s directory, not the user's project root, then run `python3 <skill-dir>/scripts/check_contract.py <contract>` before the first mesh mutation. If shell execution is unavailable, verify every required contract field manually against the template and say so explicitly; never claim the script ran. A failed contract gate means no modeling, no piece-meal fixes.

## Tool discipline

Verify tool names and schemas in the active session before use (`tools/list` for MCP tools). Never rely on remembered argument names. Use the smallest sufficient tool set per pass. The optional [tessel-module.md](references/tessel-module.md) maps intent to Tessel tools.

## Build order

One deliberate pass at a time; inspect between passes:

1. Proportion and mass — blocked out at target screen size, no small detail.
2. Silhouette signature — authored notches, overhangs, asymmetry, groundedness.
3. Facet allocation — macro planes first, then meso turns where the form changes.
4. Edge strategy — set hard/soft per true crease; bevel only catch-light edges.
5. Material separation — distinct response per material, vertex colors for local causality.
6. Topology cleanup — use [joint-patterns.md](references/joint-patterns.md) at each joint; remove n-gons, move poles off silhouette, check deformation zones.
7. Budget check and turntable audit — score all three levels with [audit-scorecard.md](references/audit-scorecard.md).

Never regenerate the whole mesh for a localized drift; undo the pass and restate invariants.

## Audit and stop

Audit at three levels: **target-size read**, **turntable / rotated view**, and **topology + budget check**. See [lowpoly-audit.md](references/lowpoly-audit.md). If you cannot see the render and the user has not confirmed, the audit item is `no`.

Score the audit before export:

```text
## Audit score

Target-size read: <0-100>
Target-size read evidence: <one concrete observation>
Turntable read: <0-100>
Turntable read evidence: <one concrete observation>
Topology + budget: <0-100>
Topology + budget evidence: <one concrete observation>
Verification: seen / user-confirmed / none
```

Pass requires overall 80 or above, no level below 60, verification of `seen` or `user-confirmed`, and one concrete evidence line per level. Run `python3 <skill-dir>/scripts/score_audit.py <audit-report>` with the same skill-relative path resolution. If shell execution is unavailable, apply the same gate by hand and state that it was checked manually; never claim the script ran. A failed score means no export.

Use [stop-condition-templates.md](references/stop-condition-templates.md) for exact wording when the brief is incoherent, budget or screen size is missing, reference permission is unclear, the render is invisible, a living-artist style is requested, or a localized fix escalates into a design change. Do not hide a stopped condition with texture or bloom.

## Definition of done

All ten must be `yes`:

1. Contract exists and predates every mesh mutation.
2. Six intake questions answered; decisive unknowns were asked, not guessed.
3. Budget and target screen size declared, then checked.
4. Silhouette reads at target size without texture or lighting help.
5. Facets follow form; no uniform primitive-facet look.
6. Hard/soft edges assigned by crease logic, not blanket flat or smooth.
7. Mirror and duplication decisions are causal.
8. Topology clean at joints and silhouette; budget respected.
9. Audit scorecard passed: overall 80+, no level below 60, verification recorded; materials distinct on turntable.
10. Provenance states AI-assisted; no example or example low-poly asset was used as a standard.

## Hard failures

Stop instead of proceeding when a Non-negotiable rule or a Step 0 row is violated, or when:

- Budget or target screen size is unknown or exceeded without approval.
- The render was never seen and the user did not confirm it.
- The audit gate did not pass.

Those rules are the source of truth; this list only names the stop conditions.

## Prompt discipline

Bad: `"low poly brass lantern, detailed, realistic, stylized"`.

Good: `"Brass hand lantern, 1,200 triangles max, read at 200 px on screen. Four planar glass panels; bevel only the handle grip and rim catch edges, keep all other edges hard. Left-side hinge only. Warm light via one emissive panel, not glow. No texture detail, no jitter, no mirrored wear."`

Translate vague adjectives into **budget + screen size + silhouette + facet/edge rules** before executing.
