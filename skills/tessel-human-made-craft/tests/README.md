# Eval Set

Fictional sessions used to check that the skill generalizes across modes. None uses Tessel `examples/` assets or a showcase sky asset. **Sky example assets are never the standard** everywhere, including non-sky evals.

## Cases

| File | Mode | Primary failure modes tested |
| --- | --- | --- |
| `brief-to-contract.md` | Pixel sky texture | wrong medium, gradient-plus-stamps, mirrored weather, prompt translation |
| `pixel-sprite.md` | Pixel sprite | mirrored arm, repeated folds, one-handed grip, 1:1 crop |
| `lowpoly-prop.md` | Low-poly prop | wrong medium (voxel temptation), all-edge bevel, material collapse, one-sided hinge |
| `character.md` | Rigged character | mirrored keyframes, linear timing, foot slide, hand-object contact |

## How to run manually

For each file, verify in order:

1. Brief is captured and decisive assumptions are asked, not invented.
2. Step 0 names default AI moves and marks each permitted or forbidden by cause.
3. Contract contains `Mirror decision`, `Duplication decision`, `Source of truth`, `References`, and AI-assisted `Provenance`.
4. Tool plan calls `tools/list` first and uses the smallest sufficient set.
5. Audit covers three scales; if the render cannot be seen, the agent asks the user instead of claiming a pass.
6. All ten items in `SKILL.md` → **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
```

The linter checks structure, links, required concepts, eval coverage, and that no file promotes `examples/` or sky examples to a standard.
