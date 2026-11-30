# Fictional Session: Stone Arch Fragment

Dry-run eval for planar simplification. Uses no example low-poly asset and no example mesh.

## 1. Brief

> "Make a broken stone arch fragment for a courtyard, 800 triangles max, read at 300 px. Quarry-cut slabs, one chipped corner, grounded on a base edge. Should feel mid-quality but stay low poly."

Captured: budget = 800 tris; target = 300 px; material = cut stone; asymmetry = one chipped corner; assumptions = static environment prop. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Uniform icosphere-like facets | Forbidden | Cut slabs are planar, not spherical |
| Bevel every slab edge | Forbidden | Only chipped corner and top rim catch light |
| Mirror the chip | Forbidden | One corner was hit |
| Subdivide flat slabs | Forbidden | Planar regions stay cheap |
| N-gon at the arch joint | Forbidden | Joint must hold |
| Floating fragment | Forbidden | Needs a ground edge |
| Texture cracks replacing form | Forbidden | Chip is geometry |

## 3. Craft contract (condensed)

```text
Intent: A broken arch fragment with one impact history.
Medium: low-mid poly static prop, 800 triangles max.
Budget allocation: silhouette 320 / joint 200 / chipped corner 160 / planar slabs 100 / hidden 20.
Target screen size: 300 px.
Silhouette signature: broken upper-left corner against a standing right leg.
Facet hierarchy: large planar slabs, meso turns only at break and joint.
Edge strategy: hard at slab joins; bevel only chipped corner and top rim.
Material count: cut stone (1 material, distinct value by plane).
Topology rules: quads at arch joint; poles on inner hidden face; no n-gon at joint.
Assumptions: static environment prop.
Source of truth: craft for chip; capture-principle for cut-stone planes.
Mirror decision: no mirrored chip; upper-left only.
Duplication decision: slab repetition allowed by quarry process, varied by cut direction.
References: none supplied; example low-poly assets are never the standard.
Invariants: 800 tris max; grounded; reads at 300 px.
Edit authorization: new prop; freeze silhouette after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "Broken stone arch, 800 tris max, read at 300 px. Planar quarry-cut slabs, no subdivision on flat faces. One chipped upper-left corner. Hard slab joins, bevel only chip and top rim. Grounded on a base edge, no mirrored chip."

Verify schemas first (`tools/list` if MCP). Smallest sufficient set: inspect → block standing leg and arch curve → author break silhouette → add chipped corner geometry → set hard edges → assign material values per plane → validate topology → count budget → save and export glb. For Tessel, see `references/tessel-module.md`.

## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
| arch slabs | hard | none | flat per plane | stone |
| arch joint | hard | none | hard at join | stone |
| chipped corner | mixed | 1 loop on break edge | hard at break | stone |
| base contact | hard | none | flat per plane | stone |
| inner hidden face | hard | none | flat per plane | stone |

## 5. Audit

- Target size: arch fragment reads at 300 px with silhouette only.
- Turntable: planar slabs stay planar; chip only on upper-left; no uniform bevel.
- Topology: no n-gon at joint, pole hidden inside, 800 tris or fewer, grounded.
- If render cannot be seen, ask the user to confirm target-size and turntable.

## Audit score

Target-size read: 92
Target-size read evidence: arch opening reads instantly at 240 px
Turntable read: 88
Turntable read evidence: voussoir joints hold from the side view
Topology + budget: 94
Topology + budget evidence: 780 tris within 800; poles hidden inside the arch
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example low-poly asset was used as a standard.
