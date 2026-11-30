# Voxel Tells

Symptoms that the build was treated as scattered cubes instead of a grid volume. Example builds are never the standard.

## 1. Scatter and broken volume

| Tell | Check | Repair |
| --- | --- | --- |
| Cubes with no solid core | Volume audit | Block the mass, then re-add surface |
| Hidden interior left in place | Budget audit | Remove unseen voxels |
| Floating piece without cause | Connection audit | Anchor it or record the cause |
| Build reads as a pile | Target-size read | Re-block silhouette and volume |

## 2. Grid failure

| Tell | Check | Repair |
| --- | --- | --- |
| Offset cube | Grid audit | Move to integer grid |
| Sub-voxel mark | Grid audit | Remove or rebuild at grid scale |
| Misaligned seam | Structure check | Align shared boundary pixels |
| Chamfer everywhere | Edge policy | Apply only where declared |

## 3. Shading and palette failure

| Tell | Check | Repair |
| --- | --- | --- |
| Per-face brightness chosen by taste | Face value audit | Reassign by declared rule |
| Contradictory shading on rotation | Rotation read | Rebuild values from the rule |
| Off-palette color | Palette audit | Map to the declared ramp |
| Random hue patches | Palette audit | Remove or assign a cause |

## 4. Symmetry and repetition

| Tell | Check | Repair |
| --- | --- | --- |
| Mirrored patch on a handed build | Mirror decision | Author the active side |
| Identical blocks with no hierarchy | Duplication decision | Vary by cause, not noise |

## Rule of thumb

Ask: **"Does this voxel exist because the grid, volume, and brief require it, or because the tool produced it?"** If the tool produced it, remove it.
