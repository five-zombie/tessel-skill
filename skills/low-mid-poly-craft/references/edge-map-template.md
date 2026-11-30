# Edge Map Template

Turn "edge strategy" from prose into an auditable table. Fill this before the first mesh mutation and re-check it after every shading pass. Example low-poly meshes are not a standard.

## Required table

```text
## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
| body panels | hard | none | flat per plane | brass |
| lens barrel | smooth | 1 loop at rim | smooth | glass |
| dial joint | hard | 0.5 unit on catch edge | hard at join | brass |
```

Columns:

- **Region** — a named mesh region from the contract, not "everything".
- **Hard/smooth** — `hard`, `smooth`, or `mixed`. Never leave blank or `auto`.
- **Bevel width** — `none` or a concrete width/loop count. Only catch-light and contact edges get a bevel.
- **Normal strategy** — what the normals actually do in that region: flat per plane, smooth, hard at crease, split at seam.
- **Material** — the material assigned to that region.

## Rules

1. Every protected region (silhouette, joint, expressive zone) must have a row.
2. A region with `hard` must correspond to a real crease, panel join, or material boundary.
3. A region with `smooth` must be a continuous form, not a way to hide bad topology.
4. `mixed` requires a note in the row or in `Edge strategy` explaining where the split happens.
5. Bevel width must be justified by contact or light catch. `none` is the default.
6. If two adjacent regions have different normal strategies, the boundary between them must be an intentional hard edge.

## Audit use

During the turntable check, read the table row by row and confirm the render matches it. During topology check, confirm the bevel loops exist only where the table says they do.

`scripts/check_contract.py` verifies that the table exists, has all five columns, and has at least one data row.
