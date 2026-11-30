# Texture Tells

Symptoms, not style preferences. A tell is cleared only when the cause is explained or repaired. Never calibrate against example textures or example texture. See [material-logic.md](material-logic.md), [scale-and-tiling.md](scale-and-tiling.md), and [light-response.md](light-response.md).

## 1. Noise and decoration

| Tell | Check | Repair |
| --- | --- | --- |
| Uniform speckle everywhere | Quiet-region test | Remove; add marks only where history allows |
| "Distressed" preset look | Material matrix | Replace with contact/weather-driven marks |
| Detail only visible at 400% | 1× read | Enlarge to survive or delete |
| Scratches with no direction cause | History line | Align with friction, grip, or tool path |

## 2. Scale

| Tell | Check | Repair |
| --- | --- | --- |
| Motif size unrelated to object size | Units-per-mark line | Restate scale then rebuild the layer |
| One grain size across metal, cloth, stone | Region matrix | Separate per material |
| Macro layer empty, micro layer busy | 1× read | Build macro value fields first |

## 3. Tiling and symmetry

| Tell | Check | Repair |
| --- | --- | --- |
| Visible grid of repeats | Repeat budget | Lower repeat count; vary at causal breakpoints |
| Seam at tile boundary | Tile-boundary audit | Align flow and value across edge |
| Mirrored grime / symmetric wear | Mirror decision | Author one side by contact history |
| Randomized stamps with same silhouette | Meso layer read | Redraw each mark from cause |

## 4. History contradiction

| Tell | Check | Repair |
| --- | --- | --- |
| Oxide on polished contact edge | Cause table | Move oxide to recess |
| Runoff going upward | Gravity check | Follow drainage direction |
| Repair patch on both sides | Handedness | Keep one patch where damage occurred |
| Grime inside a sealed cavity | Function check | Remove |

## 5. Light response

| Tell | Check | Repair |
| --- | --- | --- |
| Painted shadow in albedo | Lights-off check | Remove; keep light in lighting |
| Same highlight on all materials | Roughness matrix | Separate roughness per region |
| Glow covering a contact error | Emissive audit | Fix contact; remove glow |
| Normal map implying impossible edges | Geometry check | Reduce or rebuild relief |

## 6. Workflow

| Tell | Check | Repair |
| --- | --- | --- |
| Texture added before form is approved | Contract timestamp | Stop and fix form |
| "Make it less AI" answered with more noise | Step 0 | Diagnose the actual tell first |
| Reference copied as exact layout | References line | Reduce to principles, session-local |
| Provenance called purely human-authored | Project notes | State AI-assisted truthfully |

## Rule of thumb

Ask: **"What caused this mark, at this scale, in this region, and why is it not everywhere?"** If the answer is "the generator added detail," the tell is not cleared.
