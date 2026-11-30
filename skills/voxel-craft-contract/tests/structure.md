# Fictional Session: Stone Arch Structure

Dry-run eval for a voxel structure. No example build or showcase model is used.

## 1. Brief

> "Make a 600-voxel stone arch, readable at 100 px, 1-unit grid. Stair-step edges. Face value by palette rank. Fixed 5-color palette. No chamfer."

Captured: grid = 1; budget = 600; target = 100 px; signature = asymmetric keystone; edge = stair-step; face = palette rank; palette = fixed, 5 colors; no chamfer. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Chamfer all arch corners | Forbidden | Edge policy is stair-step |
| Brighten faces by taste | Forbidden | Face value by palette rank |
| Misaligned seam between halves | Forbidden | Grid failure, not shading |
| Mirror the keystone | Forbidden | Asymmetric keystone |
| Leave solid arch core | Forbidden | Hidden mass wastes budget |
| Add a sixth color | Forbidden | Fixed palette |

## 3. Craft contract

```text
Intent: A stone arch that reads as a constructed structure with an asymmetric keystone.
Medium: voxel art
Grid resolution: 1
Voxel budget: 600
Target screen size: 100 px
Silhouette signature: deep arch with an offset keystone on the left
Edge policy: stair-step
Face value rule: palette rank
Palette count: 5
Mirror decision: piers bilateral; keystone authored on the left only
Duplication decision: voussoirs repeat by construction, varied by cut rank
Assumptions: rank order dark mortar to light capstone; interior hollowed where unseen
Invariants: 1-unit grid, 600 voxels max, aligned seam, reads at 100 px
Edit authorization: new structure; freeze silhouette after approval
Provenance: AI-assisted
```

Count check: final build = 594 voxels, within the 600 ceiling. Shared boundary aligned on the grid.

## 4. Tool pass

Verify tool schemas before use. Smallest sufficient set: inspect grid → block piers and arch curve → author offset keystone → carve hidden mass → align seams → assign face values by palette rank → check palette → inspect at 100 px and in rotation → export.

## 5. Audit

- Target size: arch curve and left keystone read at 100 px.
- Rotation: volume holds; no seam break; rank values stay consistent.
- Grid + budget: integer grid, 594 voxels, no chamfer, no off-palette color.

## Audit score

Target-size read: 92
Target-size read evidence: tower opening reads at 240 px
Rotation read: 84
Rotation read evidence: corner chamfer holds at 180 degrees
Grid + voxel budget: 94
Grid + voxel budget evidence: 900 voxels within budget, no floating blocks
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted. No example build was used as a standard.
