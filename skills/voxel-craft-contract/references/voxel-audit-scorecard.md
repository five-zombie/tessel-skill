# Voxel Audit Scorecard

Convert the three audit levels into numbers before export. Example builds are never the standard.

## Required block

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

Weights: target-size read 40, rotation read 30, grid + voxel budget 30.

Pass rule:

```text
overall >= 80
no level below 60
Verification is seen or user-confirmed
```

`none` always fails. Tool output alone is not verification.

## Level 1: target-size read

| Score | Condition |
| --- | --- |
| 90-100 | Signature reads instantly; solid volume reads as weight; no shading help |
| 70-89 | Reads correctly; signature or weight is weak |
| 50-69 | Recognizable only with effort; form depends on detail |
| 0-49 | Unreadable at target size |

## Level 2: rotation read

| Score | Condition |
| --- | --- |
| 90-100 | Volume holds from all angles; face values stay consistent; no hidden holes or mirrored tell |
| 70-89 | One minor angle issue; core signature stable |
| 50-69 | Form collapses or shading contradicts at some angles |
| 0-49 | Build breaks on rotation |

## Level 3: grid + voxel budget

| Score | Condition |
| --- | --- |
| 90-100 | Within budget; integer grid; no hidden mass; no sub-voxel mark; chamfer only where declared |
| 70-89 | Within budget; one minor grid or edge issue |
| 50-69 | Over budget or visible grid break |
| 0-49 | Sub-voxel detail, offset cubes, or hidden mass in the silhouette |

## Repair routing

| Failed level | Next pass |
| --- | --- |
| Target-size read | Re-block volume and signature; do not add voxels |
| Rotation read | Fix the face value rule or the hidden hole, not the camera |
| Grid + voxel budget | Follow the budget repair order in `volume-and-budget.md` |
| Verification | Ask the user to confirm, or stop |

After any repair, re-score all three levels. Do not carry a previous score forward.

Run `python3 <skill-dir>/scripts/score_voxel_audit.py <audit-report>` before export, resolving `<skill-dir>` relative to this skill's `SKILL.md`, not the user's project root.
