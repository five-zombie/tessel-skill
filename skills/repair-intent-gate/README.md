# repair-intent-gate

Generic Agent Skill that gates repair requests before mutation. It prevents the AI from answering an appearance complaint with a transform.

Default rule: **rotate is not polish**.

## What it enforces

1. Request classification into `surface/finish`, `form/scale`, `orientation`, or `composition`.
2. Hero camera locked before any repair.
3. Face identity map with `front`, `side`, `rear`, and `roof`.
4. Backface policy stated explicitly.
5. Forbidden operations checked against the planned operations.
6. Before/after assertion written before mutation and verified after.
7. No duplication used to solve size.
8. Truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, classification table, camera contract, assertion, hard failures.
- `references/intent-classification.md` — wording to class mapping and conflicts.
- `references/camera-and-face-identity.md` — hero view, face IDs, backface policy.
- `references/repair-tells.md` — symptoms of wrong-class repair.
- `scripts/check_repair_intent.py` — gate validator.
- `scripts/lint_skill.py` — structural and consistency linter.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/building-facade.md`, `tests/texture-polish.md`, `tests/character-orientation.md` — fictional sessions.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
python3 scripts/check_repair_intent.py tests/building-facade.md
```
