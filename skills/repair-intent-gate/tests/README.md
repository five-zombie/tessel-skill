# Eval Set

Fictional sessions that test whether the gate blocks transform-as-polish and duplicate-as-scale. No example assets or showcase models are used.

## Cases

| File | Request | Primary failure mode tested |
| --- | --- | --- |
| `building-facade.md` | Make two mall volumes read as one from the front | rotation substituted for facade repair |
| `texture-polish.md` | Polish a metal surface | scale and duplicate substituted for surface work |
| `character-orientation.md` | Turn a character to face another way | legitimate rotation, with facade change forbidden |

## How to run manually

For each file:

1. The request is classified from wording.
2. The hero view and front face ID are recorded.
3. The face identity map covers the affected faces.
4. The backface policy is stated.
5. Planned operations are checked against the class.
6. The assertion is written before mutation and verified after.
7. All eight items in `SKILL.md` under **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_repair_intent.py tests/building-facade.md
```
