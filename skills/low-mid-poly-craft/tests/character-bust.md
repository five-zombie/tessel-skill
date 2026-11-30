# Fictional Session: Stylized Courier Bust

Dry-run eval for character topology. Uses no example low-poly asset and no example mesh.

## 1. Brief

> "Make a stylized courier bust at 900 triangles, meant to be seen at 250 px. The face must carry the character. She has a scarf over the left shoulder only. Mid-feel, not a smooth blob, not crude facets."

Captured: budget = 900 tris; target = 250 px; expressive zone = face; asymmetry = left scarf; assumptions = static bust, no deformation rig. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| All-smooth head | Forbidden | Mask/hairline needs hard crease |
| All-flat face | Forbidden | Cheeks are continuous form |
| Mirror scarf to both shoulders | Forbidden | Left shoulder only |
| Pole in the middle of the face | Forbidden | Move to hairline/hidden area |
| Even loop spacing on the head | Forbidden | Spend at eyes, jaw, nose turn |
| Random vertex jitter | Forbidden | Not structure |
| Emissive eye glow to hide contact | Forbidden | Fix geometry first |
| Budget spread evenly | Forbidden | Protect face and scarf joint |

## 3. Craft contract (condensed)

```text
Intent: A courier whose face reads at a glance.
Medium: low-mid poly bust, 900 triangles max.
Budget allocation: face 350 / hairline 150 / scarf 180 / neck-shoulder 150 / hidden 70.
Target screen size: 250 px.
Silhouette signature: scarf over the left shoulder and a tilted head.
Facet hierarchy: planar shoulder mass, meso turns at jaw and nose, implied micro in brow.
Edge strategy: smooth cheeks and jaw; hard at hairline and mask edge; scarf edges hard.
Material count: skin, cloth, hair (3).
Topology rules: quads around eyes and jaw; poles at hairline; no n-gon at scarf contact.
Assumptions: static bust, no rig.
Source of truth: craft for asymmetry; capture-principle for facial planes.
Mirror decision: head bilateral baseline, scarf and tilt authored one-sided.
Duplication decision: eyes are paired by anatomy, not copied highlights or marks.
References: none supplied; example low-poly assets are never the standard.
Invariants: 900 tris max; face reads at 250 px; left scarf only.
Edit authorization: new bust; freeze face after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "900-tri courier bust, readable at 250 px. Smooth cheeks and jaw, hard hairline, scarf over left shoulder only. Quads around eyes, poles at hairline, no n-gon at scarf contact. No jitter, no glow."

Verify schemas first (`tools/list` if MCP). Smallest sufficient set: inspect → block head and shoulder mass → author jaw/nose turns → add scarf over left shoulder → set hard/smooth per region → assign 3 materials → validate topology → count budget → save and export glb. For Tessel, see `references/tessel-module.md`.

## Edge map

| Region | Hard/smooth | Bevel width | Normal strategy | Material |
| --- | --- | --- | --- | --- |
| cheeks and jaw | smooth | none | smooth | skin |
| hairline | hard | none | hard at crease | hair |
| scarf | mixed | none on flat cloth | hard at edge | cloth |
| eye area | smooth | none | smooth | skin |
| neck | hard | none | hard at join | skin |

## 5. Audit

- Target size: face reads at 250 px; scarf asymmetry visible.
- Turntable: hairline crease holds from side; no blob smoothing; no mirrored scarf.
- Topology: poles at hairline, eyes quad-based, 900 tris or fewer, no n-gon at scarf.
- If render cannot be seen, ask the user to confirm target-size and turntable.

## Audit score

Target-size read: 88
Target-size read evidence: bust silhouette and weight shift read at 180 px
Turntable read: 84
Turntable read evidence: shoulder asymmetry holds from the side view
Topology + budget: 90
Topology + budget evidence: 900 tris within budget; no pole on the silhouette
Verification: user-confirmed

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example low-poly asset was used as a standard.
