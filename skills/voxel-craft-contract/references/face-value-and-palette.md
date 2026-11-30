# Face Value and Palette

Face values are assigned by a declared rule, not chosen one face at a time. Example builds are never the standard.

## Contract fields

```text
Face value rule: directional light / uniform / palette rank
Palette count: <N>
```

## Face value rule

| Rule | Meaning |
| --- | --- |
| `directional light` | Value determined by face orientation toward a declared light direction. Record the direction in `Assumptions`. |
| `uniform` | Every face of the same material uses the same value. No orientation shading. |
| `palette rank` | Value determined by a fixed material rank, independent of light. Record the rank order. |

Rules:

1. Choose the rule before placing faces. Never add brightness to a face after the fact.
2. The same rule applies to every material unless a region is named in `Assumptions`.
3. No blended or anti-aliased face colors. Faces use declared palette steps only.
4. A face value cannot rescue a weak silhouette. Fix the volume first.
5. Rotation must not reveal contradictory shading. The rule survives all angles.

## Palette

1. Palette count is a ceiling. Record the source (fixed or derived) in `Assumptions`.
2. Build three to five value steps before adding hue.
3. Ramps are ordered. Adjacent steps differ by value, not by random hue.
4. No off-palette color anywhere in the build.
5. Hue marks are causal: material, light, or state. A hue with no cause is noise.
6. Mirror and duplication decisions apply to color placement. Copying a highlight to both sides of a handed build is a symmetry failure.

## Audit

```text
declared rule applied | no per-face taste | no blended color | ramps ordered | no ramp drift | hues causal
```

A failed row is a shading failure, not a detail failure. Fix the rule before adding voxels.
