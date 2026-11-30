# Voxel to Poly

A voxel build can be handed to mesh work, but the grid is not a substitute for mesh craft. Example meshes and example builds are never the standard.

## Handoff block

```text
Source medium: voxel art
Grid resolution: <voxel size>
Source voxel budget: <count>
Target mesh budget: <triangles/quads>
Silhouette features that must survive: <list>
Edge policy carried over: stair-step / chamfer
Face value rule carried over: directional light / uniform / palette rank
```

## Rules

1. Decide the target mesh budget before conversion. A mesh is not "the same as the voxels".
2. Preserve silhouette features first. Grid steps that do not change the silhouette may be collapsed.
3. Carry the edge policy into the mesh edge map. A stair-step step is a hard edge; a chamfer is a declared bevel.
4. Carry the face value rule into the material decision. Do not re-light by taste during conversion.
5. Remove coplanar internal faces. Hidden voxel faces must not survive as mesh geometry.
6. Re-run the mesh audit at target size and in turntable. A passing voxel score does not transfer.

## Routing

Conversion is a mesh task. Hand off to `low-mid-poly-craft` for the mesh contract and audit. Pair with `texture-intent-contract` only if surface material intent needs a separate decision. No skill depends on another.

## Audit gate

```text
target mesh budget declared
silhouette survival list written
edge policy mapped to mesh edges
face value rule mapped to materials
internal faces removed
mesh audit scored and passed
```

If any item fails, fix the mesh contract or the build. Do not rely on automatic voxel-to-mesh conversion to preserve authored structure.
