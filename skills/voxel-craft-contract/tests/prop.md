# Fictional Session: Watchtower Prop

Dry-run eval for a voxel prop. No example build or showcase model is used.

## 1. Brief

> "Make a voxel watchtower, 1-unit grid, 400 voxels max, readable at 80 px. Solid core, no hidden interior blocks. Stair-step edges only. Face value by directional light from upper left. Fixed 6-color palette. Flag on the left turret only."

Captured: grid = 1; budget = 400; target = 80 px; signature = offset left turret; edge = stair-step; face = directional light; palette = fixed, 6 colors; asymmetry = left flag. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Scatter cubes around a tower shape | Forbidden | Solid core required |
| Leave interior blocks filled | Forbidden | Hidden mass wastes budget |
| Chamfer every edge | Forbidden | Edge policy is stair-step |
| Brighten faces by taste | Forbidden | Face value by directional light |
| Mirror the flag | Forbidden | Left turret only |
| Add a seventh color | Forbidden | Fixed palette |
| Sub-voxel window trim | Forbidden | Grid is the medium |

## 3. Craft contract

```text
Intent: A watchtower that reads as a solid structure, not a cube pile.
Medium: voxel art
Grid resolution: 1
Voxel budget: 400
Target screen size: 80 px
Silhouette signature: tall shaft with an offset left turret and flag
Edge policy: stair-step
Face value rule: directional light
Palette count: 6
Mirror decision: shaft bilateral; turret and flag authored on the left only
Duplication decision: stair runs repeat by construction, no copied wear
Assumptions: light from upper left; interior hollowed where unseen; no animation
Invariants: 1-unit grid, 400 voxels max, reads at 80 px
Edit authorization: new prop; freeze silhouette after approval
Provenance: AI-assisted
```

Count check: final build = 398 voxels, within the 400 ceiling. No hidden interior mass.

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect grid → block solid core → carve hidden interior → author turret and flag → apply stair-step edges → assign face values by directional light → check palette → inspect at 80 px and in rotation → export.

## 5. Audit

- Target size: tower and left flag read at 80 px.
- Rotation: volume holds; upper-left face values stay consistent; no hidden holes.
- Grid + budget: integer grid, 398 voxels, no sub-voxel marks, no chamfer.

## Audit score

Target-size read: 90
Target-size read evidence: hammer silhouette reads at 160 px
Rotation read: 88
Rotation read evidence: single chamfer holds at 180 degrees
Grid + voxel budget: 92
Grid + voxel budget evidence: 640 voxels within budget, interior removed
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example build was used as a standard.
