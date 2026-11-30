# Volume and Budget

A voxel build is a solid volume with an explicit count. Scattered cubes are not a build. Example builds are never the standard.

## Contract fields

```text
Grid resolution: <voxel size>
Voxel budget: <count>
Target screen size: <px>
Silhouette signature: <shape>
```

## Rules

1. Build the solid core first. Every visible surface must be backed by volume or by a declared thin-shell reason in `Assumptions`.
2. Remove hidden interior voxels. Mass that cannot be seen and cannot be reached does not spend budget.
3. Spend voxels on silhouette turns, contact zones, and expressive zones. Flat interior runs stay cheap.
4. A connected build is the default. Floating pieces require a causal reason in `Assumptions`.
5. Budget is a ceiling, not a target. If the signature cannot survive the count, escalate rather than scatter.
6. Count the final build, not the intended build. Re-count after every structural pass.
7. Target screen size decides detail. A voxel that cannot be resolved at that size is wasted budget.

## Budget table

| Zone | Priority | Rule |
| --- | --- | --- |
| Silhouette signature | highest | protected first |
| Contact and joints | high | backed by volume |
| Face-value breaks | medium | only where the declared rule needs them |
| Flat interior runs | lowest | strip hidden mass |

## Repair order when over budget

1. Remove hidden interior voxels.
2. Collapse flat interior runs to a shell where the brief allows.
3. Reduce stair-step runs that do not change the signature.
4. Remove face-value-only voxels that do not change form.
5. Escalate. Do not scatter or thin the silhouette.

## Audit

```text
solid core | no hidden mass | budget recounted | signature funded | no floating without cause
```

Any failed column routes to `voxel-tells.md`. After repair, re-count and re-check at target size and in rotation.
