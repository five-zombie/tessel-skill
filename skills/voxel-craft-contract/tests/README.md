# Eval Set

Fictional sessions that test the voxel contract before building and the score gate before export. No example build or showcase model is used.

## Cases

| File | Request | Primary failure mode tested |
| --- | --- | --- |
| `prop.md` | 400-voxel watchtower at 80 px | scattered cubes and hidden interior mass |
| `character.md` | 260-voxel courier at 72 px | mirrored patch and per-face brightness |
| `structure.md` | 600-voxel arch at 100 px | grid seams and chamfer by default |

## How to run manually

For each file:

1. The contract is written before the first voxel.
2. Grid resolution, voxel budget, target screen size, silhouette signature, edge policy, face value rule, and palette count are checked.
3. Hidden interior voxels are removed and the build is re-counted.
4. The build is inspected at target size and in rotation.
5. The audit is scored with three levels and a verification state.
6. All ten items in `SKILL.md` under **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_voxel_contract.py tests/prop.md
python3 scripts/score_voxel_audit.py tests/prop.md
```
