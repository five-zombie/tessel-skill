# Perceived Density

**Low-mid poly** means low *actual* density and mid *perceived* density. The eye judges silhouette, large value breaks, and edge quality — not triangle count.

**Example low-poly assets are never the standard.** Derive density from the brief, not from a showcase mesh.

## Budget allocation

Write the total, then assign it before modeling:

| Region | Share of budget | Why |
| --- | --- | --- |
| Silhouette / terminal edges | 30–40% | This is what reads at target size |
| Joints and contact zones | 20–30% | Deformation and attachment must survive close view |
| Expressive zone (face, grip, mechanism) | 15–25% | Where the eye lands |
| Large planar body | 10–20% | Keep flat and cheap |
| Hidden / underside | ~0% | Do not spend here |

These are starting ranges, not rules. Override from the brief and record why.

## Screen size decides detail

- Ask for target screen size or camera distance before any mark.
- A facet smaller than ~2 px at target size is wasted budget.
- Detail that only survives at 400% zoom is not craft; move it up in scale or remove it.
- Author for the closest *intended* view, not for the editor camera.

## Spend rules

1. Add a loop where the form changes direction, not at even intervals.
2. Place the minimum loops needed to hold a silhouette curve.
3. Use planar simplification on flat faces; do not triangulate noise into them.
4. Break uniform topology at causal points: seams, joints, material changes, wear.
5. If the budget is tight, protect silhouette and joints first; cut body loops.

## Do not spend on

- Every edge getting a bevel.
- Uniform subdivision for "smoothness".
- Random vertex jitter to look handmade.
- Hidden interiors and undersides.
- Detail compensated by texture instead of form.

## Budget check

At the end, count triangles/quads and compare to the contract. If over budget, remove from planar body regions first. Never silently raise the budget; ask for approval.
