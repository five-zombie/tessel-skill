# low-mid-poly-craft

Generic Agent Skill for **low-mid poly** assets: low polygon budget, mid-poly read. Not crude faceted shapes, not smoothed blobs.

Default rule: **example low-poly assets are never the standard**.

## What it enforces

1. Activation before the first mesh mutation, with a localized route for bounded technical fixes.
2. Budget and target screen size declared before modeling.
3. Step 0 diagnosis of uniform facets, blanket bevel, flat/smooth monotony, random jitter, and texture-as-rescue.
4. Polygon spend prioritized at silhouette, joints, expressive zones, and terminal edges.
5. Facet hierarchy and hard/soft edge strategy by real creases.
6. Causal mirror and duplication decisions; quad-loop rules for hinges, dials, elbows, arch corners, and cloth contact.
7. Tool schemas verified in-session; smallest sufficient tool set per pass.
8. Three-level audit with a 0-100 scorecard: overall 80+, no level below 60, verified render.
9. Platform and LOD contract for engine-bound meshes: budget per LOD, silhouette survival, UV seams, normal splits.
10. Companion routing: surface work, full audit, or repair gate, without skill dependencies.
11. Stop-condition templates for missing budget, incoherent briefs, invisible renders, style-copy requests, and escalations.
12. Ten-item definition of done with truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, companion routing, non-negotiables, workflow, score gate, done checklist.
- `references/perceived-density.md` — budget allocation and screen-space priority.
- `references/silhouette-and-proportion.md` — mass, signature, grounding, authored asymmetry.
- `references/facet-and-edge-strategy.md` — facet hierarchy, planar regions, bevels, hard/soft edges.
- `references/edge-map-template.md` — auditable per-region edge/normal/material table.
- `references/joint-patterns.md` — quad-loop rules for recurring joints.
- `references/topology-budget.md` — quads, tris, poles, n-gons, deformation zones.
- `references/material-and-shading.md` — material count, vertex colors, normal strategy.
- `references/platform-and-lod.md` — LOD budgets, silhouette survival, seams, normals, import checks.
- `references/lowpoly-tells.md` — symptom catalog.
- `references/lowpoly-audit.md` — three-level audit and repair discipline.
- `references/audit-scorecard.md` — 0-100 rubric, weights, pass threshold, repair routing.
- `references/repair-playbook.md` — exact next pass for each common failure.
- `references/stop-condition-templates.md` — ready-to-use stop responses.
- `references/tessel-module.md` — optional Tessel MCP tool mapping.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/camera-prop.md`, `tests/character-bust.md`, `tests/stone-arch.md` — fictional sessions.
- `scripts/check_contract.py` — contract gate: required decisions, budget math, edge map.
- `scripts/score_audit.py` — audit score gate: three levels, weights, threshold, verification.
- `scripts/lint_skill.py` — structural and consistency linter.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_contract.py tests/camera-prop.md
python3 scripts/score_audit.py tests/camera-prop.md
```
