# Eval Set

Fictional sessions used to check that the skill generalizes across material types and tools. None uses an example texture or example texture asset. **Example textures are never the standard** everywhere.

## Cases

| File | Material | Primary failure modes tested |
| --- | --- | --- |
| `metal-prop.md` | Brass latch | random wear, baked highlight, one roughness, contact-vs-recess logic |
| `cloth-character.md` | Woven cloak | fiber direction, mirrored wear, micro-only detail, quiet regions |
| `stone-tile-set.md` | Quarry-cut stone tiles | repeat budget, seam, procedural permission, bilateral symmetry |

## How to run manually

For each file, verify in order:

1. Brief is captured; decisive unknowns are asked, not invented.
2. Step 0 names likely AI defaults and marks each permitted or forbidden by cause.
3. Contract contains substrate, process, history, scale, source of truth, mirror decision, duplication decision, references, and AI-assisted provenance.
4. Tool plan verifies tool schemas first and uses the smallest sufficient set.
5. Audit covers 1×, 4×, and tile boundary where relevant; if the render cannot be seen, the agent asks the user.
6. All ten items in `SKILL.md` → **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
```
