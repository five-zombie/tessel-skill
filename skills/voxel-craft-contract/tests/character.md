# Fictional Session: Courier Character

Dry-run eval for a voxel character. No example build or showcase model is used.

## 1. Brief

> "Make a 260-voxel courier, readable at 72 px, 1-unit grid. Stair-step edges. Uniform face value. Fixed 8-color palette. Scarf on the left shoulder only, no mirrored patch."

Captured: grid = 1; budget = 260; target = 72 px; signature = tilted head with left scarf mass; edge = stair-step; face = uniform; palette = fixed, 8 colors; asymmetry = left scarf. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Mirror the scarf patch | Forbidden | Left shoulder only |
| Shade each face by taste | Forbidden | Uniform face value rule |
| Hollow the torso fully | Forbidden | Solid core required unless declared |
| Random shoulder cubes | Forbidden | Scatter needs structural cause |
| Sub-voxel eye highlight | Forbidden | Grid is the medium |
| Chamfer all corners | Forbidden | Edge policy is stair-step |
| Add a ninth color | Forbidden | Fixed palette |

## 3. Craft contract

```text
Intent: A courier that reads as a solid figure with a left-shoulder scarf.
Medium: voxel art
Grid resolution: 1
Voxel budget: 260
Target screen size: 72 px
Silhouette signature: tilted head with scarf mass on the left shoulder
Edge policy: stair-step
Face value rule: uniform
Palette count: 8
Mirror decision: anatomy bilateral; scarf and bag authored on the left only
Duplication decision: paired boots by anatomy, no copied marks
Assumptions: solid torso; uniform face value per material; no animation
Invariants: 1-unit grid, 260 voxels max, left scarf, reads at 72 px
Edit authorization: new character; freeze silhouette after approval
Provenance: AI-assisted
```

Count check: final build = 256 voxels, within the 260 ceiling.

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect grid → block solid torso and head → author scarf on the left → assign uniform face values by material → check palette → inspect at 72 px and in rotation → export.

## 5. Audit

- Target size: head tilt and scarf read at 72 px.
- Rotation: volume holds; no mirrored patch on the right shoulder.
- Grid + budget: integer grid, 256 voxels, uniform face values, no sub-voxel marks.

## Audit score

Target-size read: 88
Target-size read evidence: character reads at 180 px with clear handed detail
Rotation read: 86
Rotation read evidence: front and back asymmetry holds at 180 degrees
Grid + voxel budget: 90
Grid + voxel budget evidence: 720 voxels within budget, interior hollow
Verification: user-confirmed

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example build was used as a standard.
