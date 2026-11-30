# Eval Set

Fictional sessions that test whether the gate blocks transform-as-polish, duplicate-as-scale, and unmirrored intent. No example assets or showcase models are used.

## Cases

| File | Request | Primary failure mode tested |
| --- | --- | --- |
| `building-facade.md` | Make two mall volumes read as one from the front | rotation substituted for facade repair |
| `texture-polish.md` | Polish a metal surface | scale and duplicate substituted for surface work |
| `character-orientation.md` | Turn a character to face another way | legitimate rotation, with facade change forbidden |

## How to run manually

For each file:

1. The request is classified from wording.
2. The intent mirror is written in the user's words with all five parts.
3. The assumption basis is `asked` or `from brief`. No decisive value is invented.
4. Intent confidence is scored 0-100 and matches the confirmation state.
5. The hero view and front face ID are recorded.
6. The face identity map covers the affected faces.
7. The backface policy is stated.
8. Planned operations are checked against the class.
9. The assertion is written before mutation and verified after.
10. All ten items in `SKILL.md` under **Definition of done** are `yes`.

## Automated check

From the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_repair_intent.py tests/building-facade.md
```
