# Outline and Dither

Outline and dither are declared policies, not defaults. Example sprites are never the standard.

## Outline policy

```text
Outline policy: none / selective / complete
```

| Policy | Rule |
| --- | --- |
| `none` | No outline pixels. Silhouette and value carry the read. |
| `selective` | Outline only on the silhouette or on named causal boundaries. List the regions. |
| `complete` | Uniform outline on all shapes. Requires an explicit reason in `Assumptions`. |

Rules:

1. `complete` is never the automatic choice.
2. Outline width is one pixel unless the contract states otherwise.
3. An outline cannot hide a weak silhouette. Remove it and re-check at 1x.
4. Outline color comes from the declared palette.

## Dither policy

```text
Dither policy: causal / none
```

- `causal` — dither appears only where light falloff or material transition requires it. Name the regions in `Assumptions`.
- `none` — no dither anywhere.

Rules:

1. Dither is a two-step pattern, not random noise.
2. Dither never replaces a missing value step.
3. Dither never defines a silhouette or a contact edge.
4. Dither must survive at target screen size. If it merges into noise at 1x, remove it.
5. No checkerboard filler on flat regions.

## Audit

```text
outline policy applied as declared | outline removable without form loss | dither causal | dither ordered | no noise filler
```

If the sprite fails with outline and dither disabled, the form is wrong. Fix the form first.
