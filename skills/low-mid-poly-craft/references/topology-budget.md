# Topology and Budget

Topology is part of the craft contract, not an afterthought. Low budget does not excuse broken joints.

## Region budget table

```text
Region | triangles/quads | purpose | protected?
```

Fill this before modeling. Protected regions (silhouette, joints, expressive zone) are cut last.

## Quads, triangles, poles, n-gons

- Use **quads** in deformation zones and anywhere edge flow must stay predictable.
- Use **triangles** where the surface is planar or the form terminates; place them deliberately, not as automatic triangulation.
- Keep **poles off the silhouette** and out of the center of large flat faces.
- Avoid **n-gons at joints**. N-gons are acceptable only on flat caps that will be triangulated before export.
- Check that no face is flipped, degenerate, or non-manifold where the tool exposes validation.

## Deformation zones

For characters or hinged props:

1. Place loops at the joint, not across it.
2. Keep density balanced on both sides of a bend so it deforms evenly.
3. Do not mirror joint loops onto a one-sided mechanism.
4. If the asset is static, state that explicitly and do not spend deformation budget.

## LOD and screen size

- Author for the intended screen size from the brief.
- Do not create detail that will be culled by the engine's LOD before it is seen.
- If an LOD chain is required, declare it in the contract: which silhouette features survive each level.

## Repair order when over budget

1. Remove loops from planar body regions.
2. Simplify hidden undersides and interiors.
3. Reduce meso turns that do not change silhouette.
4. Ask before touching protected regions.

Never silently raise the budget. Never fix topology by applying a subdivision or decimate pass blindly; inspect the result at target size and at the joint.
