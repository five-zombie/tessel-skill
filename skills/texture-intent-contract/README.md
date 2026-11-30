# texture-intent-contract

Generic Agent Skill for texture, material, and surface-authoring sessions. It makes an AI agent decide **why a surface looks the way it does** before applying any mark: substrate, process, history, scale, tiling, and light response.

Default rule: **example textures are never the standard**.

## What it enforces

1. Activation before the first texture mutation, with a localized route for bounded technical fixes.
2. Step 0 diagnosis of noise-as-texture, random wear, mirrored grime, visible tiling, and baked light.
3. Six-question intake; decisive unknowns are asked, not invented.
4. Source of truth per region: capture, craft, or procedural with a repeat budget.
5. Scale declared in world units before any mark.
6. Albedo, roughness, normal, and emissive kept as separate decisions.
7. Tool schemas verified in-session; smallest sufficient tool set per pass.
8. Three-distance audit: 1× read, 4× craft, exported tile boundary.
9. Stop-condition templates for incoherent briefs, unclear references, invisible renders, style-copy requests, and escalations.
10. Ten-item definition of done with truthful AI-assisted provenance.

## Files

- `SKILL.md` — trigger, routing, non-negotiables, workflow, stop conditions, done checklist.
- `references/material-logic.md` — substrate, process, history, source of truth, wear placement.
- `references/scale-and-tiling.md` — units per texel, motif hierarchy, repeat budget, seams, flow.
- `references/light-response.md` — albedo vs roughness vs normal vs emissive.
- `references/texture-tells.md` — symptom catalog.
- `references/texture-audit.md` — three-distance and per-region audit.
- `references/stop-condition-templates.md` — ready-to-use stop responses.
- `references/tessel-module.md` — optional Tessel MCP tool mapping.
- `tests/README.md` — eval-set index and manual run procedure.
- `tests/metal-prop.md`, `tests/cloth-character.md`, `tests/stone-tile-set.md` — fictional sessions.
- `scripts/lint_skill.py` — structural and consistency linter.

## Check this skill

Run from the skill root:

```bash
python3 scripts/lint_skill.py
```
