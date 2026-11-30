# Fictional Session: Compact Camera Prop

Dry-run eval for low-mid poly. Uses no example low-poly asset and no example mesh.

## 1. Brief

> "Make a compact field camera prop, 1,200 triangles max, read clearly at about 200 px on screen. Matte brass body, one glass lens, dial on the right side only. It should feel mid-quality, not crude low-poly. No texture."

Captured: budget = 1,200 tris; target = 200 px; materials = brass + glass; handedness = right dial; assumptions = 200 px is the closest intended view. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Bevel every body edge | Forbidden | Only grip and rim catch light |
| Smooth the whole body | Forbidden | Brass panels have hard joins |
| Flat-shade the lens barrel | Forbidden | Continuous cylinder needs smooth |
| Put a dial on both sides | Forbidden | Right-side dial only |
| Add texture grime to look detailed | Forbidden | Form must read without texture |
| Spread 1,200 tris evenly | Forbidden | Spend on lens, dial, silhouette |
| N-gon behind the dial | Forbidden | Joint topology must hold |

## 3. Craft contract (condensed)

```text
Intent: A working field camera, not a decorative block.
Medium: low-mid poly, 1,200 triangles max.
Budget allocation: silhouette 380 / lens 300 / right dial 250 / planar body 220 / hidden 50.
Target screen size: 200 px.
Silhouette signature: lens barrel projecting from an offset body.
Facet hierarchy: planar brass panels, meso turns at lens and dial.
Edge strategy: hard at panel joins; bevel only grip and lens rim; smooth lens barrel.
Material count: brass, glass, dark grip (3).
Topology rules: quads at dial joint; pole moved off front silhouette; no n-gon at joint.
Assumptions: 200 px is closest intended view.
Source of truth: craft for dial and wear; capture-principle for brass response.
Mirror decision: no mirrored dial; right side only.
Duplication decision: no repeated screw stamps; each fastener placed at a real join.
References: none supplied; example low-poly assets are never the standard.
Invariants: 1,200 tris max; reads at 200 px; right dial only.
Edit authorization: new prop; freeze silhouette after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "Compact camera, 1,200 tris max, read at 200 px. Planar brass panels with hard joins; bevel only grip and lens rim. Smooth lens barrel, right-side dial with quad loops, no texture, no mirrored dial."

Verify schemas first (`tools/list` if MCP). Smallest sufficient set: inspect mode → block primary volumes → author lens silhouette → add right dial loops → set hard/smooth edges → assign 3 materials → validate topology → count budget → save and export glb. For Tessel, see `references/tessel-module.md`.

## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
| body panels | hard | none | flat per plane | brass |
| lens barrel | smooth | 1 loop at rim | smooth | glass |
| right dial | hard | 0.5 unit on catch edge | hard at join | brass |
| grip | smooth | 1 loop | smooth | dark grip |
| hidden back | hard | none | flat per plane | brass |

## 5. Audit

- Target size: camera reads at 200 px with silhouette only.
- Turntable: lens holds from side angles; dial only on right; no uniform bevel.
- Topology: dial joint is quad-based, pole off silhouette, 1,200 tris or fewer.
- If render cannot be seen, ask the user to confirm target-size and turntable.

## Audit score

Target-size read: 90
Target-size read evidence: camera body and lens read at 200 px without texture
Turntable read: 86
Turntable read evidence: lens mount joint stays clean at 180 degrees
Topology + budget: 92
Topology + budget evidence: 1,180 tris within 1,200; no n-gon at the lens mount
Verification: seen

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example low-poly asset was used as a standard.
