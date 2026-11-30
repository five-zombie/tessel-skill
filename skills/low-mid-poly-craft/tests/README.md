# Eval Set

Fictional sessions used to check the low-mid rule: low actual budget, mid perceived quality. None uses example low-poly or an example mesh. **Example low-poly assets are never the standard** everywhere.

## Cases

| File | Asset | Primary failure modes tested |
| --- | --- | --- |
| `camera-prop.md` | Compact camera prop | budget allocation, bevel-everywhere, texture rescue, handed dial |
| `character-bust.md` | Stylized character bust | all-smooth blob, mirrored scarf, poles on face, expression zone |
| `stone-arch.md` | Stone arch fragment | planar simplification, uniform facets, grounding, n-gons |

## How to run manually

1. Brief captured; decisive unknowns asked, not invented.
2. Step 0 names AI defaults and marks each permitted or forbidden by cause.
3. Contract contains budget, target screen size, silhouette signature, facet hierarchy, edge strategy, topology rules, mirror/duplication decisions, and AI-assisted provenance.
4. Tool plan verifies schemas first (`tools/list` if MCP) and uses the smallest sufficient set.
5. Audit covers target-size read, turntable, and topology/budget; if render cannot be seen, the agent asks the user.
6. All ten items in `SKILL.md` → **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
```
