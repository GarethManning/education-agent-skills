# AGENTS.md — Guidance for coding agents working on this repo

This repo is a library of 165 evidence-based education skills across 20 domains, packaged as modular multi-platform plugins for Antigravity, Claude/CoWork, Claude Code, and OpenAI Codex, plus Hermes Agent and any Agent Skills-compatible tool.

## Skill structure

Skills live at `skills/<domain>/<skill-name>/SKILL.md`. Do not move or rename skill folders.

## Conventions

- Preserve all YAML frontmatter fields exactly — do not remove or rename any fields (skill_id, domain, evidence_strength, evidence_sources, input_schema, output_schema, chains_well_with, etc.)
- Preserve evidence citations — every evidence_sources entry must cite named research (authors, year, finding)
- Do not weaken evidence-based guidance into generic advice
- Do not modify SKILL.md content or frontmatter when working on infrastructure, tests, or docs

## Test command

```bash
npm test
```

## After adding or editing any skill

The MCP server and generated multi-platform plugin bundles serve pre-built views — changes to `SKILL.md` files will NOT appear until all tracked views are rebuilt and committed:

```bash
python3 scripts/generate-registry.py
cd mcp-server && npm run bundle-skills && cd ..
python3 scripts/build-plugins.py
git add skills/<domain>/<skill-name>/SKILL.md registry.json mcp-server/src/skills.json plugins/ .claude-plugin/marketplace.json .agents/plugins/marketplace.json
```

CI will fail if `registry.json`, `mcp-server/src/skills.json`, or `plugins/` are out of sync with canonical skills.
