# Grid and Chamfer

The grid is the medium. A voxel off-grid or a detail smaller than a voxel cannot exist. Example builds are never the standard.

## Contract fields

```text
Grid resolution: <voxel size>
Edge policy: stair-step / chamfer
```

## Grid rules

1. Every voxel center sits on the grid. No fractional offsets.
2. No sub-voxel detail. A mark smaller than one voxel is removed or rebuilt at grid scale.
3. Grid resolution is fixed after approval. Changing it is a contract change, not a repair.
4. Check seams at shared grid boundaries for structures and tile sets. A misaligned edge is a grid failure.
5. Inspect at target size before inspecting zoomed. Zoom is an inspection aid, not the deliverable.

## Edge policy

| Policy | Rule |
| --- | --- |
| `stair-step` | Natural voxel steps only. No smoothing of the staircase. |
| `chamfer` | Corner voxels removed or replaced only at named causal edges. List the regions in `Assumptions`. |

Rules:

1. `chamfer` is never the automatic choice. It must be declared.
2. Chamfer cannot hide a weak silhouette. Remove it and re-check the signature.
3. A chamfer is not an anti-alias. Faces stay on the declared palette.
4. Edge policy applies consistently to the same feature class across the build.

## Audit

```text
integer grid | no sub-voxel mark | edge policy applied as declared | chamfer causal | seams aligned
```

Any failed column is a grid failure, not a detail failure. Fix the grid before adding voxels.
