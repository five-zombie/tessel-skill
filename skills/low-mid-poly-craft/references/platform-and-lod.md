# Platform and LOD

Good editor results can fail after engine import. Decide platform behavior before export, not after. Example meshes and example low-poly assets are not a standard.

## Required contract block

```text
Platform: <engine or renderer>
Hero budget: <triangles/quads>
LOD chain: <levels and budgets>
Silhouette features that must survive: <list>
UV seam strategy: align to hard edge / separate island
Normal strategy: split at crease / smooth by island
Import settings: <scale, normal direction, tangents>
```

## Budget per LOD

| LOD | Budget | Rule |
| --- | --- | --- |
| LOD0 | full contract budget | all silhouette features present |
| LOD1 | 50-70 percent of LOD0 | signature and joints survive; micro detail removed |
| LOD2 | 25-40 percent of LOD0 | signature only; planar regions collapsed |
| Culled | 0 | beyond target screen size |

Percentages are ceilings, not targets. If the signature cannot survive a reduction, keep the higher budget or change the LOD distance.

## Silhouette survival

Write a survival list before reduction:

```text
feature | LOD0 | LOD1 | LOD2 | failure action
```

1. A feature that fails at LOD1 is not optional detail. Restore it.
2. Reduce planar regions before reducing signature turns.
3. Never reduce a joint below the quad loop required by `joint-patterns.md`.
4. Check each LOD at its intended screen size, not at hero size.

## UV seam and hard edge

- Align UV seams to hard edges where possible.
- A hard edge may split normals; a UV seam does not have to split normals.
- If a seam crosses a smooth region, record the normal split explicitly in the edge map.
- Vertex colors survive LOD reduction only if the causal region survives.

## Normal and import checks

| Check | Failure symptom | Action |
| --- | --- | --- |
| Normal direction | dark or inverted faces | fix winding before export |
| Tangent basis | broken material response | regenerate on import |
| Scale | lighting changes after import | apply transform before export |
| Smoothing groups | creases disappear | split at the edge-map hard edges |

## Audit gate

Before export, confirm:

```text
platform block filled
each LOD checked at its screen size
signature survives each LOD
seams and normal splits recorded in the edge map
audit scorecard passed at hero size
```

If any item fails, fix the mesh or the LOD chain. Do not rely on engine-side auto-reduction to preserve authored facets.
