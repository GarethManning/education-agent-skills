# State — Education Agent Skills Library

Last updated: 29 November 2026. Independent open-source education project.

## Current milestone — v3.2.0 Flagship Educator Toolkit (`educator-toolkit`), Multi-Platform Plugins & Cross-Model Red-Team Hardening

Ready for v3.2.0 GitHub release and official plugin directory submissions (canonical `skills/` untouched):

- **Flagship Educator Plugin (`educator-toolkit` — "Evidence-Based Teaching & Curriculum"):** Built deterministically via `scripts/build-plugins.py` as 1 plugin with **8 specialty routers** (`2,081` chars / ~520 tokens startup footprint) → all **152 canonical educator skills** (Domains 1–19) in `references/*.md` + **4 specialist subagents** (`unit-architect`, `inclusion-access-partner`, `curriculum-panel-reviewer`, `pathway-orchestrator`) + Claude Code `UserPromptSubmit` protocol hook (`.claude-plugin/hooks.json`). Hardened on 29 Nov with a silent **Red-Pen Self-Audit**, **live public-archive primary-source web search** (with graceful offline fallback), **Mayer/UDL classroom slide & printable graphic-organiser craft**, and numbered 1-click follow-ups. Strictly excludes Domain 20 (`edu-student`) and quarantines all 12 explicit-only skills.
- **Cross-Model Adversarial Validation (10/10 Blind Sweep):** In untruncated head-to-head stress tests across 5 high-friction educator scenarios, upgraded `educator-toolkit` ranked **#1 on 5/5 scenarios from OpenAI Codex** and **#1 on 5/5 scenarios from Gemini** (mean blind score jumped from 4.0–4.7 → 7.0–7.6 vs. Plain AI 4.4–5.0), plus live-verified on a 12-week Grade 10 Public Forum Debate course pack and Session 4 Mayer slide deck + printable graphic organiser. Recorded in [educator-toolkit-redteam-2026-11-29.md](docs/audits/educator-toolkit-redteam-2026-11-29.md) and [master-suite-eval-2026-11-25.md](docs/audits/master-suite-eval-2026-11-25.md).
- **11-Plugin Multi-Platform Marketplace (`v3.2.0`) & Full Backwards Compatibility:** `educator-toolkit` (#1 flagship) + 8 optional modular educator packs + standalone `edu-student` + complete 165-skill `education-agent-skills` compatibility bundle, all passing `agy plugin validate --strict` (dirs + release ZIPs + marketplace schema), `claude plugin validate --profile directory --strict` (marketplace + all 11 plugins, 0 errors, 0 warnings), isolated `codex plugin` install/cache checks, 30/30 Python unit tests, and 0-token CI static gate (`evals/grade_deterministic.py --static`). Nothing previously shipped (`skills/`, portable export, Hermes, local MCP) was removed or deprecated.

---

## Previous milestone — v3.1.0 public release and hosted retirement

Gareth authorized GitHub publication, a portable download and retirement of the operated public MCP; he explicitly waived cost/usage review. Source/package preparation and independent review are complete. Both verified repository-linked Vercel projects are disconnected from Git and paused; former public MCP/signup endpoints return 503 DEPLOYMENT_PAUSED. Local stdio/self-hosted HTTP source and authentication protections remain available.

[Release v3.1.0](https://github.com/GarethManning/education-agent-skills/releases/tag/v3.1.0) is published with the portable ZIP, checksum and manifest. PR #23 merged; main-branch CI passed. Anonymous asset download/hash checks and isolated public-source Codex installation passed with plugin version 2.2.0. The release source is `c0c82fb682001177b855576e45f27cc5e786e4c4`. No new Vercel build/deployment or npm publication is part of this milestone. [Current release status](docs/tasks/release-status-2026-10-22.json), [publication/retirement record](docs/releases/v3.1.0-publication-record.md), [user update](docs/releases/v3.1.0.md).

## Earlier local build record

The following captures the accepted local build before publication; its uncommitted/unreleased wording is historical and superseded only for this explicitly authorized release. The original nine audit artifacts and protected skill content remain unchanged.


Last updated: 22 October 2026. This is an independent open-source educational library.

## Current local build

Branch: `codex/agent-skills-standards-quality-2026-10-22`, based on `6bbbce418f82e11044009c9f3b7373a354de5bd0`. The build is uncommitted and has not been pushed, published or deployed. Real client settings and the hosted service were not changed.

Gareth authorized implementing the standards/quality plan and adding an introductory explanation of standards alignment. All implementation packets, introductory/contributor documentation and independent reviews are complete. The local build is ready for handoff.

- Added a deterministic portable Agent Skills profile with complete metadata, resources and licenses preserved; canonical rich source paths remain intact.
- Fixed Codex marketplace installation and supplied 12 matching explicit-only policy sidecars.
- Repaired safe YAML parsing, literal input substitution, dependency/security bounds and unsupported OAuth capability advertising. Added prepack and packaged CLI checks.
- Completed 37 targeted educational revisions and reorganized eight guides' optional examples (two overlap). There are 43 distinct changed canonical skills; 122 remain unchanged, including all 108 initially marked keep.
- Repaired the existing Learning Target guide's nested-fence MCP truncation, restoring its full original method without rewriting it.
- Regenerated `registry.json` and `mcp-server/src/skills.json`: 165 skills, 20 domains, 165 prompts and 157 tools.

## Verified combined result

- Official reference `skills-ref 0.1.0`, pinned upstream `69ef37e9424c0a7ea9dd2293b559e43ec8176379`: portable validation 165/165 and discovery-prompt generation 165/165. Canonical extended sources are a separate profile.
- Project source validation: 165 checked, zero errors, one retained advisory (Learning Target guide is 517 lines).
- Full MCP suite: 75 passed, including complete bundle parity and packaged stdio CLI.
- Library suite: 21 passed; one hosted-only smoke deliberately skipped.
- Export suite: 15 passed; repeat export content hashes identical.
- Root and MCP dependency audits: zero reported vulnerabilities.
- Final isolated Codex installation/listing: 165 skills, 20 domains, 12 policies and all eight reference files copied byte-identically. Final isolated Hermes read check: 165 listed; selected main/metadata files and moved example accessible.
- Original nine audit artifacts and all 108 keep-source hashes remain unchanged.

Source-content SHA256: `a2e71fa05cde2ea2ebccd875023ebb0368c11379beb1fe165c1e0debd12938dc`. This includes working skill/resource/license bytes, not documentation or a new Git commit.

Authoritative evidence: [current build verification](docs/audits/agent-skills-build-verification-2026-10-22.md), [165-row implementation ledger](docs/audits/agent-skills-build-dispositions-2026-10-22.csv), [quality change log](docs/audits/skill-quality-change-log.md), and [compact build status](docs/tasks/build-status-2026-10-22.json). Earlier audit matrices remain historical baseline results.

## Limits and next step

Local implementation, documentation, validation and independent review are complete. There is no known implementation blocker in the accepted packets. Actual model selection/adherence, real-user session activation, remote GitHub Actions, Node 20 / Python 3.11 CI execution, hosted deployment and learning outcomes were not tested. Format compatibility and source review do not certify educational effectiveness.

Optional future work is recorded in the verification report; no mandatory model benchmark, new platform or skill rewrite is pending. Any future commit/publication/hosted deployment requires its own authorized step. Preserve current local work and new resource files. The previous May 2026 state remains available at the inherited Git revision; its downstream ideas do not establish a current product affiliation or dependency.
