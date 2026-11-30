# Repair Playbook

One change at a time. Restate invariants and the exact region before each pass. Never add polygons, texture, or glow to hide a symptom without diagnosing its cause. Example low-poly meshes are not a standard.

## 1. Silhouette fails at target size

**Symptom:** unrecognizable, reads as cube stack or blob in silhouette mode.

**Diagnosis:** proportion or signature is wrong. This is a form failure.

**Next pass:** block out primary volumes again. Change one proportion or one signature decision. No facets, no materials, no texture.

**Stop if:** the user will not approve a form change. Do not polish around it.

## 2. Over budget

**Symptom:** triangle/quad count exceeds the contract.

**Diagnosis:** budget was spent on regions the eye does not read.

**Next pass, in order:**

1. Remove loops from planar body regions.
2. Simplify hidden undersides and interiors.
3. Reduce meso turns that do not change the silhouette.
4. Ask before touching protected regions.

**Stop if:** the design cannot survive the budget. Ask whether the budget or the design should change.

## 3. Looks crude / faceted

**Symptom:** uniform triangles everywhere, primitive-facet look.

**Diagnosis:** facets follow the primitive, not the form; continuous regions are flat-shaded.

**Next pass:** keep macro planes planar, smooth the continuous regions, and keep hard edges only at real creases. Do not subdivide.

**Stop if:** smoothing requires hiding bad topology. Fix topology first.

## 4. Looks blobby / too smooth

**Symptom:** no readable creases, soft mass without structure.

**Diagnosis:** smooth shading applied to machined corners, panel joins, or material boundaries.

**Next pass:** split true creases hard; update the edge map. Do not add random notches.

**Stop if:** the crease has no structural cause. Leave the form continuous.

## 5. Bevel everywhere

**Symptom:** every edge catches the same highlight.

**Diagnosis:** bevel used as a default style rather than a contact/light decision.

**Next pass:** keep bevels only on grip, rim, and catch-light edges. Set all other edges to hard with no bevel. Update the edge map.

**Stop if:** removing bevels exposes broken joint topology. Repair the joint first.

## 6. Mirrored or repeated detail

**Symptom:** same scar, dial, or patch on both sides; identical modules.

**Diagnosis:** symmetry chosen for convenience, not function.

**Next pass:** author the active side separately. For manufactured repeats, keep the repeat but vary by cut direction, wear, or placement hierarchy.

**Stop if:** the subject is genuinely bilateral and the process symmetric. Then mirroring is allowed and should be recorded as such.

## 7. Texture or glow used as rescue

**Symptom:** detail reads only in texture, emissive, or bloom.

**Diagnosis:** geometry does not carry the read.

**Next pass:** disable texture/emissive and re-check silhouette. Rebuild the missing form in geometry within budget.

**Stop if:** budget makes the form impossible. Ask for a budget or design change.

## 8. Topology fails at a joint

**Symptom:** n-gon at joint, pole on silhouette, pinching on rotation.

**Diagnosis:** loops placed across the joint instead of around it.

**Next pass:** rebuild with quads around the joint, move the pole into a hidden planar region, re-check turntable.

**Stop if:** repair exceeds budget. Escalate.

## After any repair

Re-run all three audit levels: target-size read, turntable, topology + budget. Update the edge map if shading changed. Re-count triangles/quads.
