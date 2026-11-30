# Eval Set

Fictional sessions that test the pixel contract before drawing and the score gate before export. No example sprite or showcase art is used.

## Cases

| File | Request | Primary failure mode tested |
| --- | --- | --- |
| `icon.md` | 32x32 app icon at 32 px | anti-aliasing and zoom-only detail |
| `character-sprite.md` | 48x64 courier sprite at 64 px | mirrored wear and random dither |
| `tile-set.md` | 16x16 stone tiles at 16 px | palette drift and ramp failure |

## How to run manually

For each file:

1. The contract is written before the first pixel.
2. Canvas size, target screen size, palette policy, outline policy, and dither policy are checked.
3. The sprite is inspected at 1x and at target zoom.
4. The audit is scored with three levels and a verification state.
5. All ten items in `SKILL.md` under **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_pixel_contract.py tests/icon.md
python3 scripts/score_pixel_audit.py tests/icon.md
```
