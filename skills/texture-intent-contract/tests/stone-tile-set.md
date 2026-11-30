# Fictional Session: Quarry-Cut Stone Tile Set

Dry-run eval for tiling. Uses no example texture and no example texture asset.

## 1. Brief

> "Make a seamless stone floor tile set for a courtyard. Quarry-cut slabs, three tile variants, walked on for years. Must tile without a visible grid at normal camera distance."

Captured: substrate = quarry-cut stone; process = cut slabs; history = foot traffic, rain runoff; read distance = normal camera; assumptions = three variants, muted cool tone. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| One tile mirrored to four quadrants | Forbidden | Quarry slabs are not bilateral by default |
| Random cracks on every tile | Forbidden | Cracks follow stress and joints |
| Seam hidden by noise | Forbidden | Seam must be solved, not masked |
| Three variants with identical wear | Forbidden | Traffic path differs per placement |
| Wet shine on all tiles | Forbidden | Rain runs off; only low points stay damp |
| Repeat count undeclared | Forbidden | Need a repeat budget before marks |

## 3. Craft contract (condensed)

```text
Intent: Courtyard floor that has been walked on, not a decorative pattern.
Substrate and process: Quarry-cut stone slabs, three variants.
History: Foot traffic on walking lines; damp in low joints.
Scale: 40 cm per slab; 1 mm/texel; readable at 1x, stone grain at 4x.
Light response: High roughness; damp joints lower roughness only in low points.
Tiling and flow: Repeat budget max 3 across visible floor; seam continuous in value and grain direction.
Regions: slab face (quiet + traffic), joints (damp/oxide), chip edges (contact).
Assumptions: Three variants, muted cool tone.
Source of truth: procedural for cut grain; craft for chips and damp joints.
Mirror decision: No mirrored quadrants; each variant authored separately.
Duplication decision: Cut grain repeats by process; cracks and chips are placed by stress and joints.
References: None supplied; example textures are never the standard.
Invariants: No visible grid at 1x; three distinct variants; seams continuous.
Edit authorization: New tile set; freeze variant silhouettes after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "Three quarry-cut stone slab variants, 40 cm each. Cut grain repeats by process. Chips at slab edges; damp only in low joints. 1 mm/texel, readable at 1×. Repeat budget max 3. No mirrored quadrants, no painted grid."

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect tile bounds → establish base value per variant → lay cut grain direction → place joint damp and chips → set roughness → inspect exported tile boundary at 1× → save and export. For Tessel, see `references/tessel-module.md`.

## 5. Audit

- 1×: no visible grid; variants distinct but same material family.
- 4×: grain direction consistent; chips at edges and joints; damp only in low points.
- Tile boundary: value, direction, and mark density continuous across all four edges.
- If render cannot be seen, ask the user to confirm all three distances.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example texture was used as a standard.
