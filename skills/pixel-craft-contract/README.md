# pixel-craft-contract

Generic Agent Skill for pixel art. A pixel image is a grid medium, not a low-resolution illustration.

Default rule: **example sprites are never the standard**.

## What it enforces

1. Activation before the first pixel, with a localized route for bounded fixes.
2. Canvas size and target screen size declared before drawing.
3. Palette source, palette count, outline policy, and dither policy declared before drawing.
4. Integer pixels only: no anti-aliasing, no subpixel marks, nearest-neighbor scaling.
5. Silhouette and value hierarchy carry the read; dither explains light or material.
6. Causal mirror and duplication decisions.
7. Three-level audit scored 0-100: overall 80+, no level below 60, verified render.
8. Companion routing without skill dependencies.
9. Stop conditions for missing canvas or palette and invisible renders.
10. Ten-item definition of done with truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, failure modes, contract, score gate, done checklist.
- `references/grid-and-scale.md` — canvas size, 1x read, nearest-neighbor, no anti-aliasing.
- `references/palette-discipline.md` — palette source, count, ramps, value hierarchy.
- `references/outline-and-dither.md` — outline policies and causal dither.
- `references/pixel-tells.md` — symptom catalog.
- `references/pixel-audit-scorecard.md` — 0-100 rubric and repair routing.
- `references/stop-condition-templates.md` — ready-to-use stop responses.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/icon.md`, `tests/character-sprite.md`, `tests/tile-set.md` — fictional sessions.
- `scripts/check_pixel_contract.py` — contract gate before the first pixel.
- `scripts/score_pixel_audit.py` — audit score gate before export.
- `scripts/lint_skill.py` — structural and consistency linter.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_pixel_contract.py tests/icon.md
python3 scripts/score_pixel_audit.py tests/icon.md
```
