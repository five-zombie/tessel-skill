# Fictional Session: Brass Latch

Dry-run eval for metal. Uses no example texture and no example texture asset.

## 1. Brief

> "Texture a brass latch on a 19th-century travel case. It has been opened by hand many times. Read clearly at normal game camera distance. No text, no glow."

Captured: substrate = brass; process = cast then hand-finished; history = repeated thumb contact; read distance = normal game camera; assumptions = "old" means used, not corroded through. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Uniform scratch noise over the whole latch | Forbidden | Only the thumb path and edges see friction |
| Same roughness on brass and the case leather | Forbidden | Different materials respond differently |
| Painted bright edge in albedo | Forbidden | Polish is roughness, not painted light |
| Oxide evenly over all faces | Forbidden | Oxide belongs in recesses and under the screw heads |
| Mirror wear to both sides | Forbidden | Latch is opened from one side |
| Fine scratches only visible at 400% | Forbidden | Must survive the 1× read |

## 3. Craft contract (condensed)

```text
Intent: A working latch that shows repeated use.
Substrate and process: Cast brass, hand-finished at the touch edge.
History: Thumb contact on the lifting edge; dust in recesses.
Scale: 0.5 mm/texel; readable at 1x, craft visible at 4x.
Light response: Low roughness at contact edge; high roughness in recesses. No emissive.
Tiling and flow: None; surface is unique.
Regions: contact edge (polish), recesses (oxide), flat face (quiet).
Assumptions: "old" = used, not destroyed.
Source of truth: craft for contact marks; capture-principle for oxide location.
Mirror decision: No mirrored wear; only the near-side edge is polished.
Duplication decision: No repeated scratch stamps; each mark follows the thumb path.
References: None supplied; example textures are never the standard.
Invariants: Brass reads as brass at 1x; flat face stays quiet.
Edit authorization: New texture; freeze contact edge after approval.
Provenance: AI-assisted.
```

## 4. Tool pass

Translate first: "Brass latch. Thumb-polished edge only. Oxide in recesses and under screw heads. 0.5 mm/texel, readable at 1×. Roughness low at contact, high in recesses. Flat face quiet. No painted highlight."

Verify the active tool's schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect surface → set restricted palette → establish base value → paint contact polish → paint recess oxide → set roughness per region → inspect at 1× and 4× → save and export. For Tessel, see `references/tessel-module.md`.

## 5. Audit

- 1×: brass reads as brass; latch still functional-looking.
- 4×: polish only on thumb path; oxide only in recesses; no random scratches.
- Tile boundary: N/A (unique surface).
- If render cannot be seen, ask the user to confirm 1× and 4×.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example texture was used as a standard.
