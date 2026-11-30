# repair-intent-gate

Generic Agent Skill that gates repair requests before mutation. It prevents the AI from answering an appearance complaint with a transform, and requires the AI to mirror the user's intent before any change is made.

Default rule: **rotate is not polish**.

## What it enforces

1. Request classification into `surface/finish`, `form/scale`, `orientation`, or `composition`.
2. Intent mirror with five parts, written in the user's words.
3. Assumption basis of `asked` or `from brief`; `invented` fails the gate.
4. Intent confidence score from 0 to 100, consistent with confirmation state.
5. Hero camera locked before any repair.
6. Face identity map with `front`, `side`, `rear`, and `roof`.
7. Backface policy stated explicitly.
8. Forbidden operations checked against the planned operations.
9. Before/after assertion written before mutation and verified after.
10. No duplication used to solve size. Truthful AI-assisted provenance.

## Confidence scale

| Score | State | Action |
| --- | --- | --- |
| 0-40 | Decisive detail missing or wording conflicts | Stop. Ask. |
| 41-70 | Class known, hero view or face identity inferred | Ask for confirmation. |
| 71-89 | Class, view, and assertion clear, no user confirmation | Low-risk repair only; confirmation pending. |
| 90-100 | User confirmed the intent mirror | Proceed. Done only after the post-check. |

## Files

- `SKILL.md` — trigger, routing, classification table, intent mirror, confidence scale, camera contract, assertion, hard failures.
- `references/intent-classification.md` — wording to class mapping, conflicts, and mirror check.
- `references/camera-and-face-identity.md` — hero view, face IDs, backface policy.
- `references/repair-tells.md` — symptoms of wrong-class repair or missing intent.
- `scripts/check_repair_intent.py` — gate validator, including confidence and confirmation checks.
- `scripts/lint_skill.py` — structural and consistency linter.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/building-facade.md`, `tests/texture-polish.md`, `tests/character-orientation.md` — fictional sessions.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_repair_intent.py tests/building-facade.md
python3 scripts/check_repair_intent.py tests/texture-polish.md
python3 scripts/check_repair_intent.py tests/character-orientation.md
```
