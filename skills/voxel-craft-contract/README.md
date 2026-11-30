# voxel-craft-contract

Generic Agent Skill for voxel art. A voxel build is a grid volume, not scattered cubes.

Default rule: **example builds are never the standard**.

## What it enforces

1. Activation before the first voxel, with a localized route for bounded fixes.
2. Grid resolution and voxel budget declared before building.
3. Target screen size, silhouette signature, edge policy, face value rule, and palette count declared before building.
4. Solid volume first; hidden interior voxels removed.
5. Sub-voxel detail, offset cubes, and random scatter forbidden.
6. Face values assigned by the declared rule, not chosen after the fact.
7. Causal mirror and duplication decisions.
8. Three-level audit scored 0-100: overall 80+, no level below 60, verified render.
9. Voxel-to-poly handoff rules and companion routing without skill dependencies.
10. Stop conditions for missing grid or budget and invisible renders.
11. Ten-item definition of done with truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, failure modes, contract, score gate, done checklist.
- `references/volume-and-budget.md` — solid volume, hidden mass, budget priority.
- `references/grid-and-chamfer.md` — grid resolution, stair-step versus chamfer, sub-voxel limits.
- `references/face-value-and-palette.md` — face value rule, palette count, ramp discipline.
- `references/voxel-tells.md` — symptom catalog.
- `references/voxel-audit-scorecard.md` — 0-100 rubric and repair routing.
- `references/voxel-to-poly.md` — handoff rules for mesh conversion.
- `references/stop-condition-templates.md` — ready-to-use stop responses.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/prop.md`, `tests/character.md`, `tests/structure.md` — fictional sessions.
- `scripts/check_voxel_contract.py` — contract gate before the first voxel.
- `scripts/score_voxel_audit.py` — audit score gate before export.
- `scripts/lint_skill.py` — structural and consistency linter.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_voxel_contract.py tests/prop.md
python3 scripts/score_voxel_audit.py tests/prop.md
```
