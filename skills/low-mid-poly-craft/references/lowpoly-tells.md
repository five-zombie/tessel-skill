# Low-Poly Tells

Symptoms, not style preferences. A tell clears only when the cause is explained or repaired. Never calibrate against example low-poly or example meshes.

## 1. Form and silhouette

| Tell | Check | Repair |
| --- | --- | --- |
| Cube stack / icosphere primitive | Target-size silhouette | Rebuild with primary volumes and a signature |
| Unrecognizable at target size | Silhouette mode | Fix proportion before detail |
| Floating or over-centered | Ground line | Add weight shift and contact |
| Symmetric detail on handed object | Mirror decision | Author the active side |

## 2. Facets and edges

| Tell | Check | Repair |
| --- | --- | --- |
| Uniform facet size | Face-size read | Redistribute to silhouette and joints |
| Bevel on every edge | Turntable | Keep only catch-light and contact edges |
| All flat shaded | Normal read | Smooth continuous regions |
| All smooth shaded | Crease read | Split true creases hard |
| Random vertex jitter | Close view | Remove; add causal notches |

## 3. Budget and topology

| Tell | Check | Repair |
| --- | --- | --- |
| Budget undeclared | Contract | Ask before modeling |
| Budget over with no approval | Count | Cut planar regions first |
| N-gon at a joint | Topology inspect | Rebuild with quads |
| Pole on silhouette | Turntable | Move pole into a planar region |
| Even subdivision everywhere | Wireframe | Add loops only at direction changes |

## 4. Material and shading

| Tell | Check | Repair |
| --- | --- | --- |
| One material for all substances | Region matrix | Separate 2–4 materials |
| Random vertex-color speckle | Close view | Tie color to contact or wear |
| Glow hiding a bad joint | Emissive audit | Fix joint, remove glow |
| Texture compensating for form | Texture-off read | Rebuild silhouette |

## 5. Workflow

| Tell | Check | Repair |
| --- | --- | --- |
| Detail added before proportion approved | Contract timestamp | Stop and fix form |
| "Make it less low poly" answered with subdivide | Step 0 | Change facet allocation instead |
| Example mesh used as reference board | References line | Reduce to principles, session-local |
| Provenance called purely human-authored | Project notes | State AI-assisted truthfully |

## Rule of thumb

Ask: **"What caused this polygon, this crease, and this material boundary — and why is it here instead of everywhere?"** If the answer is "the generator does this to all meshes," the tell is not cleared.
