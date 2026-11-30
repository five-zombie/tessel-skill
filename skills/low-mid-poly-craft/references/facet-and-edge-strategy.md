# Facet and Edge Strategy

Facets must follow form. The goal is mid-feel with a low budget, not a uniform faceted shell.

## Facet hierarchy

| Layer | Job | Budget behavior |
| --- | --- | --- |
| Macro planes | Carry the large form and value breaks | Cheap, planar, few loops |
| Meso turns | Hold curvature at real direction changes | Add loops only where direction changes |
| Micro implied | Suggested by shading, vertex color, or material | No geometry cost |

If micro detail needs geometry to read at target size, it is not micro — reclassify it or delete it.

## Planar regions

- Keep large faces planar. Do not subdivide a flat panel to "make it low poly".
- A plane with one extra corner loop is a tell when nothing caused the loop.
- Break a plane only at a seam, joint, material change, or wear point.

## Bevel discipline

- Bevel **only** edges that catch light or receive contact: handle rims, grips, panel borders, terminal edges.
- A bevel on every edge is the fastest way to look generatively uniform.
- Vary bevel width by function: grip edges get more, hidden structural edges get none.
- If the budget cannot afford bevel loops, use a hard edge with a small normal offset instead of adding geometry.

## Hard vs smooth

- **Hard** at true creases: panel joins, machined corners, material boundaries.
- **Smooth** where form is continuous: curved bodies, rounded grips, organic masses.
- Blanket flat shading reads crude. Blanket smoothing reads blobby. Both are hard failures for low-mid.
- Never use smoothing to hide bad topology.

## Tells and repairs

| Tell | Repair |
| --- | --- |
| Uniform facet size everywhere | Redistribute to silhouette and joints |
| Icosphere-triangle pattern | Rebuild with macro planes |
| Bevel on every edge | Keep only catch-light and contact edges |
| Flat shading on a curved body | Smooth the continuous region |
| Smooth shading on a machined corner | Split the crease hard |
| Jittered vertices | Remove; add causal notches instead |

## Rule of thumb

Ask: **"What form change caused this facet or this edge treatment?"** If the answer is "the generator subdivides everything," the decision is not made.
