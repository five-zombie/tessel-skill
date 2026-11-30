# tessel-human-made-craft

Agent skill for Tessel MCP asset sessions. It makes an AI agent author assets that read as intentionally made by defining its own quality standard **without using Tessel's bundled example assets or sky showcase assets as a reference or benchmark**.

Default rule: **sky asset contoh ngak boleh jadi standard**.

## What it enforces

1. **Activation routing** — full workflow for design decisions; localized route for bounded technical fixes.
2. **Step 0 — diagnose AI failure modes first**: duplication, mirroring, wrong medium grammar, uniform bevel/noise, over-centering, and sky gradient-plus-stamps.
3. **Brief intake with assumptions** — decisive guesses must be asked, not invented.
4. **Capture vs craft decision** — marks require a source of truth that can produce them.
5. **Reference policy** — principles only; example arrangements and living-artist styles are forbidden; explicit permission is session-local.
6. **Craft contract** written before the first mutation, including mirror and duplication decisions.
7. **Tool discipline** — call `tools/list` every session; use the smallest sufficient tool set; never rely on remembered names.
8. **Three-scale audit** plus visual tell catalog and sky-specific checks before export.
9. **Stop conditions with ready-to-use templates** for impossible briefs, unclear references, invisible final renders, style-copy requests, and escalations.
10. **Ten-item definition of done** and truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, non-negotiables, workflow, stop conditions, done checklist.
- `references/ai-failure-modes.md` — duplication and mirroring, plus wrong medium, assumptions, source-of-truth, and reference drift.
- `references/visual-ai-tells.md` — symptom catalog including sky and workflow tells.
- `references/sky-assets.md` — first-principles sky light-field rules; sky examples are not standard.
- `references/craft-contract.md` — the decision record template.
- `references/mcp-tool-playbook.md` — tool mapping per Tessel mode, with `tools/list` drift rule.
- `references/artifact-audit.md` — pre-export audit and repair discipline.
- `references/stop-condition-templates.md` — ready-to-use responses for stops and escalations.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/brief-to-contract.md`, `tests/pixel-sprite.md`, `tests/lowpoly-prop.md`, `tests/character.md` — fictional sessions across modes.
- `scripts/lint_skill.py` — structural and consistency linter.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
```
