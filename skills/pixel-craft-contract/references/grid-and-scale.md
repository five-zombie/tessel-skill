# Grid and Scale

Pixel art is an integer grid. A mark that only exists between pixels is not part of the medium. Example sprites are never the standard.

## Contract fields

```text
Canvas size: <WxH px>
Target screen size: <N px>
Scale rule: nearest-neighbor only, no anti-aliasing
```

## Rules

1. Every coordinate is an integer pixel. No fractional offsets.
2. No anti-aliasing at draw time and no smoothing at export time.
3. No subpixel highlights, hairlines that vanish at 1x, or single-pixel noise justified as texture.
4. Scale only with nearest-neighbor. Never upscale with bilinear or bicubic filtering.
5. The target screen size decides detail. If a mark disappears at that size, remove it.
6. Check the sprite at 1x before checking it zoomed. Zoom is an inspection aid, not the deliverable.
7. For tile sets, keep a shared grid and consistent edge pixels; seams are a grid failure, not a shading failure.

## Scale table

| Target | Rule |
| --- | --- |
| 1x | Signature must read with no outline or dither help |
| 2x-4x | Same pixels, nearest-neighbor only |
| Above 4x | Inspect only; do not add detail for this view |

## Audit

```text
integer coordinates | no anti-aliasing | no subpixel mark | reads at 1x | seams aligned
```

Any failed column routes to `pixel-tells.md`. After repair, re-check at 1x and at target zoom.
