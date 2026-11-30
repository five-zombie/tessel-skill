# Material and Shading

Mid-feel depends on **material separation** as much as form. One uniform surface makes a low-poly mesh read crude.

## Material count

- Use the fewest materials that still separate distinct substances: usually 2–4 for a prop.
- Each material needs a distinct response: roughness, specular width, transmission, or emissive behavior.
- Do not let brass, glass, and cloth share one hue, one roughness, and one highlight.
- If the tool limits material count, use vertex colors plus a shading strategy, and record the limitation.

## Vertex colors

- Vertex colors are for **causal** variation: wear at contact, oxide in recesses, soot near heat, dye at edges.
- Do not paint random color noise across the mesh to simulate detail.
- A vertex color region must line up with a facet or edge; color floating across topology is a tell.
- Keep quiet regions quiet.

## Normal strategy

| Region | Strategy |
| --- | --- |
| Planar machined face | Hard edges, flat normals per plane |
| Continuous curved body | Smooth normals |
| True crease | Split/hard normal at the crease only |
| Emissive panel | Own material, no glow spill used to hide geometry |

Avoid all-flat and all-smooth presets. Both are low-poly tells.

## Emissive and light

- Emissive must come from a stated source: a panel, a flame, a lamp.
- Do not use bloom to hide a weak silhouette or a bad joint.
- Check that emitted light matches the material around it; a glowing surface is not automatically a glowing material.

## No texture rescue

If the silhouette fails, texture, normal maps, and bloom are not solutions. Fix the form. If the asset must stay within a low budget and still cannot read, stop and ask whether the budget or the design should change.
