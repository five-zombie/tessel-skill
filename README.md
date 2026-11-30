# Agent Skills Collection

A collection of installable Agent Skills. Each skill is a self-contained directory with a `SKILL.md`, optional `references/`, `scripts/`, `tests/`, and `agents/openai.yaml`. Users install only the skills they need.

Compatible with Codex, Antigravity (`agy`), and other skills-compatible agents.

## Included skills

- `tessel-human-made-craft` — guides AI agents designing assets through Tessel MCP from the first prompt, so results read as intentionally authored instead of generatively uniform. Diagnoses duplication and mirroring first, writes a causal craft contract before the first mutation, and audits before export. Bundled example assets and showcase sky assets are never the standard.
- `texture-intent-contract` — generic texture/material skill. Forces substrate, process, history, scale, tiling, and light-response decisions before any texture mark, then audits at three distances. Tool-agnostic with an optional Tessel MCP module. Example textures are never the standard.
- `low-mid-poly-craft` — generic low-poly skill for "mid feel but low poly". Declares polygon budget and target screen size first, spends facets on silhouette and joints, controls hard/soft edges, scores the three-level audit from 0-100, and covers joint loops and platform LODs. Example low-poly assets are never the standard.
- `repair-intent-gate` — generic gate for repair requests. Mirrors user intent with a 0-100 confidence score, rejects invented assumptions, locks the hero camera, records face identity, and blocks transform-as-polish before any mutation.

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
│   └── validate-skill-package.py
├── tests/
│   └── test_skill_packages.py
└── skills/
    ├── tessel-human-made-craft/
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
    └── texture-intent-contract/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── light-response.md
        │   ├── material-logic.md
        │   ├── scale-and-tiling.md
        │   ├── stop-condition-templates.md
        │   ├── tessel-module.md
        │   ├── texture-audit.md
        │   └── texture-tells.md
        ├── scripts/lint_skill.py
        ├── tests/
        │   ├── README.md
        │   ├── cloth-character.md
        │   ├── metal-prop.md
        │   └── stone-tile-set.md
    ├── low-mid-poly-craft/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── audit-scorecard.md
        │   ├── edge-map-template.md
        │   ├── facet-and-edge-strategy.md
        │   ├── joint-patterns.md
        │   ├── lowpoly-audit.md
        │   ├── lowpoly-tells.md
        │   ├── material-and-shading.md
        │   ├── perceived-density.md
        │   ├── platform-and-lod.md
        │   ├── repair-playbook.md
        │   ├── silhouette-and-proportion.md
        │   ├── stop-condition-templates.md
        │   ├── tessel-module.md
        │   └── topology-budget.md
        ├── scripts/check_contract.py
        ├── scripts/score_audit.py
        ├── scripts/lint_skill.py
        ├── tests/
        │   ├── README.md
        │   ├── camera-prop.md
        │   ├── character-bust.md
        │   └── stone-arch.md
    └── repair-intent-gate/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── camera-and-face-identity.md
        │   ├── intent-classification.md
        │   └── repair-tells.md
        ├── scripts/check_repair_intent.py
        ├── scripts/lint_skill.py
        └── tests/
            ├── README.md
            ├── building-facade.md
            ├── character-orientation.md
            └── texture-polish.md
```

## Install individual skills

Replace `<owner>/<repo>` with this repository's GitHub owner and name after publishing:

```bash
npx skills add <owner>/<repo> --skill tessel-human-made-craft
npx skills add <owner>/<repo> --skill texture-intent-contract
npx skills add <owner>/<repo> --skill low-mid-poly-craft
npx skills add <owner>/<repo> --skill repair-intent-gate
```

Manual install: copy the desired `skills/<name>/` directory into your agent's skills directory (for example `.agents/skills/<name>/`).

## Install as an Antigravity plugin

`plugin.json` declares the plugin manifest; the `skills/` layout supplies the skills. No Antigravity-specific duplicate of `SKILL.md` is required.

```bash
agy plugin install https://github.com/<owner>/<repo>.git
```

The plugin installs with all skills available as `/agent-skills:<skill-name>`.

## Add a new skill

1. Use `create-skill` (or create the folder manually) under `skills/<skill-name>/`.
2. Add `SKILL.md` with frontmatter `name`, `description`, and `metadata.short-description`.
3. Add `agents/openai.yaml` so the skill can be invoked implicitly.
4. Put supporting material in `references/`, `scripts/`, and `tests/` inside that same skill folder. Keep each skill self-contained; do not reach into another skill's files.
5. Add the skill to the "Included skills" list in this README.
6. Run the validators locally, then let CI validate the whole collection:

```bash
python3 scripts/validate-skill-package.py skills/<skill-name>/
python3 -m unittest discover -s tests -v
python3 skills/tessel-human-made-craft/scripts/lint_skill.py
python3 skills/texture-intent-contract/scripts/lint_skill.py
python3 skills/low-mid-poly-craft/scripts/lint_skill.py
python3 skills/low-mid-poly-craft/scripts/check_contract.py skills/low-mid-poly-craft/tests/camera-prop.md
python3 skills/low-mid-poly-craft/scripts/score_audit.py skills/low-mid-poly-craft/tests/camera-prop.md
python3 skills/repair-intent-gate/scripts/lint_skill.py
python3 skills/repair-intent-gate/scripts/check_repair_intent.py skills/repair-intent-gate/tests/building-facade.md
```

The generic validator enforces package structure and links for every skill. The per-skill linter enforces that skill's own rules and eval coverage.

## License

MIT — see [LICENSE](LICENSE).
