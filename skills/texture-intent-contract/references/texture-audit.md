# Texture Audit

Audit before selecting a repair pass, before calling a surface done, and after export. Judge the texture against the contract and its causes — never against example textures or example texture.

## Three distances

1. **1× read.** At the intended viewing distance, does the material read correctly? Is the macro value field intentional? Does the silhouette still carry the design?
2. **4× craft.** Enlarged, do marks have causes? Check contact edges, recesses, seams, weave/grain direction, and region boundaries.
3. **Tile boundary.** For repeating textures, inspect the actual exported seam at 1×. Check value, direction, and mark density, not just pixel equality.

If you cannot see the render, ask the user to confirm all three. Do not claim a pass from scene state alone.

## Region matrix re-check

For every region in the contract, verify:

- substrate and process still match the brief;
- source of truth (`capture` / `craft` / `procedural`) explains every mark;
- quiet regions still have no marks;
- scale and repeat budget were respected;
- roughness, normal, and emissive are separate from albedo.

## Cross-material pass

Unrelated materials must not share one hue, roughness, mark scale, or highlight. Check metal vs cloth vs stone vs skin separately. A single uniform surface language across all of them is a hard failure.

## Stop triggers

- A decisive item was guessed instead of asked.
- A mark has no cause or contradicts history.
- A baked shadow or highlight lives in albedo.
- Texture is being used to hide a form, anatomy, or material mismatch.
- A localized fix would change substrate, scale, symmetry, or an approved master.
- The render cannot be seen and the user has not confirmed the three distances.

## Repair discipline

One deliberate change at a time. Restate invariants and the exact region before each pass. Prefer a localized edit over regenerating the whole surface. Undo a drifting pass. After resizing, masking, or export, re-inspect all three distances again.

Before declaring done, run all ten items of **Definition of done** in `SKILL.md`. Every item must be `yes`.
