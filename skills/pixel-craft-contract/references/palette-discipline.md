# Palette Discipline

A palette is a declared system, not a collection of convenient colors. Example sprites are never the standard.

## Contract fields

```text
Palette source: fixed / derived
Palette count: <N>
```

## Source rules

- `fixed` — the user supplied a palette. Every color comes from it. No additions.
- `derived` — the palette is generated from the brief and recorded in the contract. It is fixed after approval.

## Palette count

| Count | Use |
| --- | --- |
| 2-4 | icon, glyph, high-contrast silhouette |
| 5-12 | character sprite, small prop |
| 13-32 | larger sprite, tile set with material variation |

Counts above 32 require an explicit reason in `Assumptions`. A large palette is not a substitute for value hierarchy.

## Rules

1. Build three to five value steps before adding hue.
2. Ramps must be ordered. Adjacent ramp steps differ by value, not by random hue.
3. No off-palette color, including anti-aliasing artifacts introduced by tools.
4. No ramp drift between tiles. The same material uses the same ramp in every tile.
5. Hue marks are causal: material, light, or state. A hue with no cause is noise.
6. Mirror and duplication decisions still apply to color placement. Copying a highlight to both sides of a handed sprite is a symmetry failure.

## Audit

```text
all colors in palette | ramps ordered | value hierarchy reads at 1x | no ramp drift | hues causal
```

A failed row is a palette failure, not a detail failure. Fix the ramp before adding pixels.
