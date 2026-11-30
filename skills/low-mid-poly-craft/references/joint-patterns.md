# Joint Patterns

Topology rules for recurring joints. These are loop rules, not example meshes. Example meshes and example low-poly assets are not a standard.

## Required table

```text
joint | quad path | pole location | n-gon | budget rule
```

Fill this table before modeling any joint named in the contract.

| Joint | Quad path | Pole location | N-gon | Budget rule |
| --- | --- | --- | --- | --- |
| dial | around the cylinder, loops concentric with the dial | hidden back face | forbidden | protect the joint before the surrounding panel |
| hinge | around the pin, loops parallel to the pin axis | inner planar face | forbidden | reduce adjacent planar panels first |
| elbow | around the bend, loops following the turn | inner planar face | forbidden | spend on the outer silhouette turn |
| arch corner | around the curve, loops following the curve | inner hidden face | forbidden | keep the outer silhouette turn |
| scarf contact | around the contact patch, loops following the cloth edge | hairline or hidden side | forbidden | protect the expressive zone |
| panel join | along the join, loops on both sides | flat interior | forbidden | planar regions stay cheap |

## Rules

1. Quad loops go **around** the joint, never across it.
2. Poles sit on hidden or planar regions. No pole on the silhouette or in an expressive zone.
3. N-gons are forbidden at every joint. A joint with an n-gon fails topology regardless of visual quality.
4. A joint gets budget before the panels that lead into it.
5. If a joint cannot be built with quads inside budget, reduce adjacent planar regions or escalate. Do not add an n-gon.
6. Bevel loops belong only where the edge-map table allows them. A bevel cannot repair a broken joint loop.
7. Deformation zones need even loop spacing; static props do not.

## Audit

For each joint in the contract, confirm:

```text
joint id | quad loop intact | pole hidden | no n-gon | within allocation
```

If any column fails, route the repair through `repair-playbook.md` section 8 before re-scoring the audit.
