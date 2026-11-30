# Tessel Skill

A collection of installable game-asset craft skills. Each skill is a self-contained directory with a `SKILL.md`, optional `references/`, `scripts/`, `tests/`, and `agents/openai.yaml`. Users install only the skills they need.

Compatible with Codex, Antigravity (`agy`), and other skills-compatible agents.

## Shared anti-slop standard

Human-made-feel is the governing standard of this collection: visible authorship, motivated decisions, causal marks, and truthful AI-assisted provenance. Every skill enforces it in its own medium through a contract before mutation and an audit before export. No skill owns the standard; the six skills are peers.

## Included skills

- `tessel-human-made-craft` — Tessel MCP session skill for deliberate asset authoring. Writes a causal craft contract before the first mutation and audits before export. Bound to Tessel MCP tools.
- `texture-intent-contract` — generic texture/material skill. Forces substrate, process, history, scale, tiling, and light-response decisions before any texture mark, then audits at three distances. Tool-agnostic with an optional Tessel MCP module.
- `low-mid-poly-craft` — generic low-poly skill for "mid feel but low poly". Declares polygon budget and target screen size first, spends facets on silhouette and joints, controls hard/soft edges, scores the three-level audit from 0-100, and covers joint loops and platform LODs.
- `repair-intent-gate` — generic gate for repair requests. Mirrors user intent with a 0-100 confidence score, rejects invented assumptions, locks the hero camera, records face identity, and blocks transform-as-polish before any mutation.
- `pixel-craft-contract` — generic pixel art skill. Declares canvas size, target screen size, palette source and count, outline policy, dither policy, and nearest-neighbor scaling before the first pixel. No anti-aliasing or subpixel marks. Scores a three-level audit before export.
- `voxel-craft-contract` — generic voxel art skill. Declares grid resolution, voxel budget, target screen size, silhouette signature, edge policy, face value rule, and palette count before the first voxel. Removes hidden interior mass and scores a three-level audit before export.

## Choose by request

Install only the skill that matches the request. These are routing hints, not dependencies; no skill loads another automatically.

| Request | Skill |
| --- | --- |
| Pixel art, sprites, icons, tiles | `pixel-craft-contract` |
| Voxel art, block builds, grid models | `voxel-craft-contract` |
| Low-mid poly meshes, game-ready props | `low-mid-poly-craft` |
| Surfaces, materials, texture intent | `texture-intent-contract` |
| Tessel MCP sessions with a craft contract and pre-export audit | `tessel-human-made-craft` |
| Repair, polish, or fix an existing asset | `repair-intent-gate` |

For a voxel build that becomes a mesh, use `voxel-craft-contract` first, then `low-mid-poly-craft`.

When rows overlap, choose by the decision the request actually needs: **repair gate** for a fix to an existing asset, **medium contract** for a medium-specific decision, **Tessel session skill** only for the session-level craft contract and cross-domain audit slice. A companion table inside a `SKILL.md` is an optional second slice, never an automatic load.

The skills deliberately share one workflow shape: decide intent and write a contract before the first mutation, then audit before export. That is the shared anti-slop standard above, not a call chain — activate one skill at a time. Each skill enforces human-made-feel in its own medium; no skill owns the standard. Companion routing tables in each `SKILL.md` state when another skill is relevant, and never override the precedence above.

## Repository layout

```text
.
├── .github/workflows/validate-skill.yml
├── .gitignore
├── LICENSE
├── README.md
├── package.json
├── plugin.json
├── scripts/
│   ├── check_metadata.py
│   ├── check_tooling_parity.py
│   └── validate-skill-package.py
├── tests/
│   ├── test_lowmid_contract.py
│   ├── test_pixel_contract.py
│   ├── test_prose_skill_linters.py
│   ├── test_repo_guards.py
│   ├── test_repair_gate.py
│   ├── test_skill_packages.py
│   └── test_voxel_contract.py
└── skills/
    ├── tessel-human-made-craft/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── references/
    │   │   ├── ai-failure-modes.md
    │   │   ├── artifact-audit.md
    │   │   ├── craft-contract.md
    │   │   ├── mcp-tool-playbook.md
    │   │   ├── sky-assets.md
    │   │   ├── stop-condition-templates.md
    │   │   └── visual-ai-tells.md
    │   ├── scripts/lint_skill.py
    │   └── tests/
    │       ├── README.md
    │       ├── brief-to-contract.md
    │       ├── character.md
    │       ├── lowpoly-prop.md
    │       └── pixel-sprite.md
    ├── texture-intent-contract/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── references/
    │   │   ├── light-response.md
    │   │   ├── material-logic.md
    │   │   ├── scale-and-tiling.md
    │   │   ├── stop-condition-templates.md
    │   │   ├── tessel-module.md
    │   │   ├── texture-audit.md
    │   │   └── texture-tells.md
    │   ├── scripts/lint_skill.py
    │   └── tests/
    │       ├── README.md
    │       ├── cloth-character.md
    │       ├── metal-prop.md
    │       └── stone-tile-set.md
    ├── low-mid-poly-craft/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── references/
    │   │   ├── audit-scorecard.md
    │   │   ├── edge-map-template.md
    │   │   ├── facet-and-edge-strategy.md
    │   │   ├── joint-patterns.md
    │   │   ├── lowpoly-audit.md
    │   │   ├── lowpoly-tells.md
    │   │   ├── material-and-shading.md
    │   │   ├── perceived-density.md
    │   │   ├── platform-and-lod.md
    │   │   ├── repair-playbook.md
    │   │   ├── silhouette-and-proportion.md
    │   │   ├── stop-condition-templates.md
    │   │   ├── tessel-module.md
    │   │   └── topology-budget.md
    │   ├── scripts/check_contract.py
    │   ├── scripts/score_audit.py
    │   ├── scripts/lint_skill.py
    │   └── tests/
    │       ├── README.md
    │       ├── camera-prop.md
    │       ├── character-bust.md
    │       └── stone-arch.md
    ├── repair-intent-gate/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── references/
    │   │   ├── camera-and-face-identity.md
    │   │   ├── intent-classification.md
    │   │   └── repair-tells.md
    │   ├── scripts/check_repair_intent.py
    │   ├── scripts/lint_skill.py
    │   └── tests/
    │       ├── README.md
    │       ├── building-facade.md
    │       ├── character-orientation.md
    │       └── texture-polish.md
    ├── pixel-craft-contract/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── references/
    │   │   ├── grid-and-scale.md
    │   │   ├── outline-and-dither.md
    │   │   ├── palette-discipline.md
    │   │   ├── pixel-audit-scorecard.md
    │   │   ├── pixel-tells.md
    │   │   └── stop-condition-templates.md
    │   ├── scripts/check_pixel_contract.py
    │   ├── scripts/score_pixel_audit.py
    │   ├── scripts/lint_skill.py
    │   └── tests/
    │       ├── README.md
    │       ├── icon.md
    │       ├── character-sprite.md
    │       └── tile-set.md
    └── voxel-craft-contract/
        ├── README.md
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── volume-and-budget.md
        │   ├── grid-and-chamfer.md
        │   ├── face-value-and-palette.md
        │   ├── voxel-tells.md
        │   ├── voxel-audit-scorecard.md
        │   ├── voxel-to-poly.md
        │   └── stop-condition-templates.md
        ├── scripts/check_voxel_contract.py
        ├── scripts/score_voxel_audit.py
        ├── scripts/lint_skill.py
        └── tests/
            ├── README.md
            ├── prop.md
            ├── character.md
            └── structure.md
```

## Install individual skills

Install from the canonical repository slug:

```bash
npx skills add five-zombie/tessel-skill --skill tessel-human-made-craft
npx skills add five-zombie/tessel-skill --skill texture-intent-contract
npx skills add five-zombie/tessel-skill --skill low-mid-poly-craft
npx skills add five-zombie/tessel-skill --skill repair-intent-gate
npx skills add five-zombie/tessel-skill --skill pixel-craft-contract
npx skills add five-zombie/tessel-skill --skill voxel-craft-contract
```

Manual install: copy the desired `skills/<name>/` directory into your agent's skills directory (for example `.agents/skills/<name>/`).

## Install as an Antigravity plugin

`plugin.json` declares the plugin manifest; the `skills/` layout supplies the skills. No Antigravity-specific duplicate of `SKILL.md` is required.

```bash
agy plugin install https://github.com/five-zombie/tessel-skill.git
```

The plugin installs with all skills available as `/tessel-skill:<skill-name>`. The canonical project name is `tessel-skill` in both `package.json` and `plugin.json`; renaming either one changes the install namespace.

## Add a new skill

1. Use `create-skill` (or create the folder manually) under `skills/<skill-name>/`.
2. Add `SKILL.md` with frontmatter `name`, `description`, and `metadata.short-description`.
3. Add `agents/openai.yaml` so the skill can be invoked implicitly.
4. Put supporting material in `references/`, `scripts/`, and `tests/` inside that same skill folder. Keep each skill self-contained; do not reach into another skill's files.
5. Add the skill to the "Included skills" list in this README.
6. Run the validators locally, then let CI validate the whole collection:

```bash
python3 scripts/validate-skill-package.py skills/<skill-name>/
python3 scripts/check_metadata.py
python3 scripts/check_tooling_parity.py
python3 -m unittest discover -s tests -v
python3 skills/tessel-human-made-craft/scripts/lint_skill.py
python3 skills/texture-intent-contract/scripts/lint_skill.py
python3 skills/low-mid-poly-craft/scripts/lint_skill.py
python3 skills/low-mid-poly-craft/scripts/check_contract.py skills/low-mid-poly-craft/tests/camera-prop.md
python3 skills/low-mid-poly-craft/scripts/score_audit.py skills/low-mid-poly-craft/tests/camera-prop.md
python3 skills/repair-intent-gate/scripts/lint_skill.py
python3 skills/repair-intent-gate/scripts/check_repair_intent.py skills/repair-intent-gate/tests/building-facade.md
python3 skills/pixel-craft-contract/scripts/lint_skill.py
python3 skills/pixel-craft-contract/scripts/check_pixel_contract.py skills/pixel-craft-contract/tests/icon.md
python3 skills/pixel-craft-contract/scripts/score_pixel_audit.py skills/pixel-craft-contract/tests/icon.md
python3 skills/voxel-craft-contract/scripts/lint_skill.py
python3 skills/voxel-craft-contract/scripts/check_voxel_contract.py skills/voxel-craft-contract/tests/prop.md
python3 skills/voxel-craft-contract/scripts/score_voxel_audit.py skills/voxel-craft-contract/tests/prop.md
```

The generic validator enforces package structure and links for every skill. The per-skill linter enforces that skill's own rules and eval coverage.

## Repository integrity checks

Skills are copied as standalone directories, so the scorer and linter scripts are intentionally duplicated inside each skill rather than imported from a shared module. Two repo-level guards keep that duplication from drifting silently:

```bash
python3 scripts/check_metadata.py        # canonical name, version sync, README/skill inventory
python3 scripts/check_tooling_parity.py  # scorer shape + shared linter checks across skills
```

Both run in CI. When adding a skill or changing a scorer/linter, run them locally first. `npm run validate` runs both; `npm test` runs the unit suite.

Every audit score must carry one concrete evidence line per level (for example, a visible silhouette fact or a measured budget figure). All three shipped scorers reject a report that omits any evidence line.

## License

MIT — see [LICENSE](LICENSE).
