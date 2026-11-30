# Scale and Tiling

Scale is the most-skippped texture decision. A mark with no world size is decoration.

## Declare scale before marks

Write both numbers in the contract:

- `units per texel` or `units per mark` — for example 0.5 mm/texel, 2 cm per brick.
- `viewing distances` — the distance where it must read (1×) and the distance where craft may exist (4×).

A detail that only appears at 400% zoom and vanishes at 1× is not craft. Either enlarge it to survive the read distance or remove it.

## Motif hierarchy

| Layer | Size relative to object | Job |
| --- | --- | --- |
| Macro | 1/2 to 1/4 of the object | Value field, wear zones, major material change |
| Meso | 1/10 to 1/40 | Causal marks: weave, chips, seams, polish |
| Micro | below 1/100 | Subtle roughness only, never the main read |

Do not let micro carry the design. If the macro layer is empty, no amount of micro detail will fix it.

## Repeat budget

- State how many times a motif may repeat across the visible surface.
- Repeat is acceptable when the process repeats: woven cloth, quarry-cut stone, stamped metal.
- Repeat is a tell when the process is unique: a hand-carved prop, a one-off worn tool, skin.
- Break repeats at causal points: contact edges, seams, joins, direction changes. Do not break them randomly.

## Seam discipline

1. Mark which edges may tile and which must be unique.
2. Check value, direction, and mark density across the boundary, not just pixel equality.
3. A seam hidden by geometry is allowed; a seam hidden by noise is not.
4. After export, re-inspect the actual tile boundary at 1×.

## Flow and direction

- Weave, wood grain, brushed metal, runoff, and pile all have a direction caused by process or gravity.
- Declare direction per region. Mirror only where the object is bilateral and the process is symmetric.
- Flat bilateral texture on a one-sided object is a tell.

## Procedural permission test

Procedural texture is permitted only when all three are true:

1. The process itself repeats.
2. Scale and repeat budget are written down.
3. Breakpoints are causal, not random.

Otherwise use craft marks or stop.
