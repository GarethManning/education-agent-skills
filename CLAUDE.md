# Education Agent Skills Library — Claude Code Entry Point

## What this is
165 evidence-based education skills across 20 domains for curriculum design, lesson planning, assessment, and student-facing AI learning support. CC BY-SA 4.0. Packaged as modular multi-platform plugins (`plugins/<pack>/` generated from `plugin-catalog.json`) for Antigravity, Claude/CoWork, Claude Code, and OpenAI Codex, plus local/self-hosted MCP source, a portable Agent Skills download, and Hermes selected-install guidance. The library-operated public MCP service retired with v3.1.0; public signup is no longer offered.

## Stack
TypeScript (77.9%), Python (16.7%). Playwright for testing. Skills are structured markdown (SKILL.md) with YAML frontmatter. MCP server in mcp-server/ subdirectory. CI via GitHub Actions.

## Test
`npx playwright test`

## Read at session start
1. STATE.md — current build state. If it doesn't exist, note its absence and proceed. Do not create one from guesses — create it at session end from verified work.
2. This file
3. README.md — installation methods, skill format, architecture
4. ARCHITECTURE.md — three-layer system design
5. EVIDENCE.md — evidence strength ratings and methodology
6. EXCLUSIONS.md — what was deliberately excluded and why

## Critical build workflow
After adding or editing ANY skill, these four steps are mandatory before committing:
1. `python3 scripts/generate-registry.py` — regenerates `registry.json`
2. `cd mcp-server && npm run bundle-skills && cd ..` — rebuilds `mcp-server/src/skills.json`
3. `python3 scripts/build-plugins.py` — rebuilds `plugins/` and both root `marketplace.json` files
4. Stage canonical `SKILL.md`, `registry.json`, `mcp-server/src/skills.json`, `plugins/`, `.claude-plugin/marketplace.json`, and `.agents/plugins/marketplace.json`
CI will fail if any generated view is out of sync with canonical `skills/`.

## 20 domains
ai-learning-science, ai-literacy, curriculum-alignment, curriculum-assessment, eal-language-development, environmental-experiential-learning, explicit-instruction, global-cross-cultural-pedagogies, historical-thinking, inclusive-design, literacy-critical-thinking, memory-learning-science, montessori-alternative-approaches, original-frameworks, professional-learning, questioning-discussion, self-regulated-learning, student-learning, systems-thinking, wellbeing-motivation-agency

## Key conventions
- Every skill must cite named research — no skills without evidence grounding
- Evidence strength rated: strong, moderate, emerging, or original (honestly labelled)
- YAML schema headers mandatory: skill_id, domain, evidence_strength, evidence_sources, input_schema, output_schema, chains_well_with
- Skills live in skills/<domain>/<skill-name>/SKILL.md
- Original frameworks (Domain 15) clearly labelled as practitioner-originated
- Orchestrator/composite skills always have: Evidence Space, Component Evidence, Synthesis Evidence, Appropriate Use, and Dependency Maintenance sections. The composite pathway is always labelled emerging until independently tested.

## Commit
`git add -A && git commit -m "[description]" && git push`

## STATE.md
Maintain at repo root. Update at session end: what was done, what was verified, what's next. Commit STATE.md separately from feature work.

### Second Brain Save Discipline
After any session that produces a meaningful commit or changes project state, save a context memory to Second Brain via the MCP (secondbrain-lemon-alpha.vercel.app/mcp) describing what shipped, what changed, and what's next. Every save MUST include:
1. The project name in the content (e.g. "Strive: shipped new analytics dashboard")
2. "Source: [this repo name]" as the last line of the content
3. "project: [slug]" in the note field

This feeds the project entity compiler, which runs every 2 hours. If the save doesn't mention the project by name, it won't be compiled into the entity page.
