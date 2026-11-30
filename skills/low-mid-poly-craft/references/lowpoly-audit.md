# Low-Poly Audit

Audit before selecting a repair pass, before calling a mesh done, and after export. Judge against the contract — never against example low-poly or example meshes.

## Three levels

1. **Target-size read.** Use silhouette mode. Does the object read instantly? Is there a signature outline? Is it grounded, with a weight shift instead of over-centering?
2. **Turntable / rotated view.** Rotate around the mesh. Check that the silhouette holds from other angles, materials stay distinct, hard/soft edges behave, and no mirrored or repeated module becomes obvious.
3. **Topology + budget.** Count triangles/quads against the contract. Check joints, poles, n-gons, flipped faces, and deformation zones. Run the tool's topology validation if available.

If you cannot see the render and the user has not confirmed levels 1 and 2, those items are `no`. Scene state alone is not proof.

## Scored audit

Convert the three levels into numbers before export. See [audit-scorecard.md](audit-scorecard.md) for the rubric.

```text
## Audit score

Target-size read: <0-100>
Turntable read: <0-100>
Topology + budget: <0-100>
Verification: seen / user-confirmed / none
```

Weights are 40 / 30 / 30. Pass requires overall 80 or above, no level below 60, and verification of `seen` or `user-confirmed`. Run `python3 <skill-dir>/scripts/score_audit.py <audit-report>` with `<skill-dir>` resolved relative to this skill's `SKILL.md`, not the project root. A failed score routes to the repair playbook by failed level. Do not carry a previous score forward after a repair.

## Region re-check

For every region in the contract:

- facet count matches its allocation;
- hard/soft edge choice matches the real crease;
- mirror and duplication decisions still hold;
- material response is distinct;
- vertex colors, if any, align with a causal facet or edge.

## Stop triggers

- Budget or target screen size is missing.
- Silhouette fails at target size.
- Texture or glow is being used to hide form.
- A localized fix would change silhouette, proportion, symmetry, or an approved master.
- Topology at a joint cannot be repaired within budget.
- Render cannot be seen and user has not confirmed.

## Repair discipline

One deliberate change at a time. Restate invariants and the exact region before each pass. Prefer a localized edit over regenerating the mesh. Undo a drifting pass. After any repair, re-run all three levels.

Before declaring done, run all ten items of **Definition of done** in `SKILL.md`. Every item must be `yes`.
