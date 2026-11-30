# Fictional Session: Woven Courier Cloak

Dry-run eval for cloth. Uses no example texture and no example texture asset.

## 1. Brief

> "Texture a courier's woven cloak for a third-person game. It is worn at the right shoulder from carrying a satchel strap and frayed at the hem. Should read as cloth, not fur or leather."

Captured: substrate = woven wool; process = loom-woven; history = strap friction on right shoulder, hem fray from walking; read distance = third-person camera; assumptions = muted dye, no pattern. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Uniform fuzzy noise across the cloak | Forbidden | Wool has weave direction; fuzz gathers at rubbed edges |
| Mirrored shoulder wear | Forbidden | Satchel strap is on one side |
| Fray on every hem segment equally | Forbidden | Fray follows drag path and contact |
| Cloth given metal-like sharp highlight | Forbidden | Cloth has broad soft sheen |
| Micro fibers that vanish at 1× | Forbidden | Meso weave must carry the read |
| Dye pattern invented from a reference | Forbidden | Brief says no pattern |

## 3. Craft contract (condensed)

```text
Intent: A working courier cloak, not a decorative cape.
Substrate and process: Woven wool, loom process, muted dye.
History: Right-shoulder strap friction; hem drag fray.
Scale: 2 mm per weave motif; readable at 1x, weave at 4x.
Light response: High roughness, broad soft sheen along fiber direction. No sharp specular.
Tiling and flow: Weave may repeat; direction follows the cut of the cloth.
Regions: right shoulder (polish/flatten), hem (fray), center back (quiet).
Assumptions: Muted dye, no pattern.
Source of truth: procedural for weave; craft for shoulder and hem marks.
Mirror decision: No mirrored wear; left shoulder stays quiet.
Duplication decision: Weave repeats by process; fray marks authored at drag points.
References: None supplied; example textures are never the standard.
Invariants: Reads as cloth at 1x; center back stays quiet; right shoulder worn.
Edit authorization: New texture; freeze wear zones after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "Woven wool cloak. Loom weave direction follows the cut. Right shoulder flattened by a satchel strap; hem frayed at drag points. 2 mm weave motif, readable at 1×. High roughness, broad soft sheen. Center back quiet."

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect surface → establish base value → lay weave direction → add shoulder friction → add hem fray → set roughness → inspect at 1× and 4× → save and export. For Tessel, see `references/tessel-module.md`.

## 5. Audit

- 1×: reads as cloth; right shoulder visibly different from left.
- 4×: weave direction consistent; fray at drag points only; no random fuzz.
- Tile boundary: weave repeat checked at exported edge; value and direction continuous.
- If render cannot be seen, ask the user to confirm all three distances.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example texture was used as a standard.
