# Pixel Tells

Symptoms that the medium has been treated as a low-resolution image instead of a grid. Example sprites are never the standard.

## 1. Blur and anti-aliasing

| Tell | Check | Repair |
| --- | --- | --- |
| Soft edge pixels | 1x view | Replace with hard palette steps |
| Bilinear export | Scale rule | Re-export nearest-neighbor |
| Fractional placement | Grid audit | Move to integer coordinates |

## 2. Subpixel and zoom-only detail

| Tell | Check | Repair |
| --- | --- | --- |
| Highlight vanishes at 1x | Target-size read | Remove or rebuild with a full pixel |
| Hairline breaks on rotation | Grid audit | Use a solid step |
| Detail added for 4x view | Scale rule | Delete it |

## 3. Palette drift

| Tell | Check | Repair |
| --- | --- | --- |
| Off-palette color | Palette audit | Map to the declared ramp |
| Uneven ramp spacing | Value hierarchy | Rebuild the ramp |
| Different tile materials share wrong ramp | Source rule | Reassign by material cause |

## 4. Outline and dither failure

| Tell | Check | Repair |
| --- | --- | --- |
| Outline on every shape | Outline policy | Apply selective or none |
| Outline hides weak form | Silhouette test | Remove outline, fix form |
| Random checkerboard | Dither policy | Replace with ordered two-step or remove |
| Dither defines the edge | 1x view | Rebuild the edge as solid pixels |

## 5. Symmetry and repetition

| Tell | Check | Repair |
| --- | --- | --- |
| Mirrored wear on a handed sprite | Mirror decision | Author the active side |
| Identical tiles with no hierarchy | Duplication decision | Vary by cause, not by noise |

## Rule of thumb

Ask: **"Does this mark exist because the grid and the brief require it, or because the tool produced it?"** If the tool produced it, remove it.
