# Multi-Platform Plugin Guide (Antigravity, Claude, Claude Code & Codex)

The Education Agent Skills Library is packaged around a **single-install Evidence-Based Teaching & Curriculum** plus **curated modular packs** and a **strictly isolated Student Study Coach**:

- **Primary Front Door (Educators):** **`educator-toolkit`** — 1 plugin with **8 lightweight specialty routers** (~550 tokens system-prompt overhead) + **4 specialist subagents** loading any of the **152 canonical educator skills** (Domains 1–19) on demand from `references/`, while keeping `edu-student` strictly separate.
- **Modular Educator Packs (Optional Curated Installs):** 8 standalone specialty plugins (`edu-core`, `edu-literacy`, `edu-inclusion`, `edu-ai`, `edu-experiential`, `edu-leadership`, `edu-history`, `edu-systems`) for teams that want strict single-domain scoping or opt-in governance.
- **Standalone Learner Mode (Domain 20, 13 Skills):** **`edu-student`** — strictly isolated Student Study Coach with a Claude Code `UserPromptSubmit` anti-bypass hook and Antigravity `rules/AGENTS.md` role lock.
- **Complete All-in-One Bundle:** `education-agent-skills` (all 165 skills flat, retained for full v3.1.0 backwards compatibility and offline mirrors).

---

## The 10-Second Rule: Which Plugin Should I Pick?

- **Most teachers, lecturers, curriculum leads, and instructional designers:** Install **`educator-toolkit`** (1 install gives you all 152 educator skills across 8 specialty routers with ~6.6× lower context overhead than a 3-pack modular stack).
- **Teams wanting curated / scoped installs:** Install **`edu-core`** plus 1–2 modular packs below (every `edu-core` + 1–2 pack combo stays under 15,200 chars in Claude Code).
- **Students / study-mode sandbox:** Install **`edu-student` ALONE** in a separate learner workspace.

### Primary Front Door — Evidence-Based Teaching & Curriculum (Domains 1–19, 152 Skills)

| Plugin ID | Name | Footprint | What It Covers | Custom Agents |
|---|---|---|---|---|
| **`educator-toolkit`** | **Evidence-Based Teaching & Curriculum** *(Start Here)* | 8 routers → 152 skills (~2.2k chars) | All 8 educator specialties via 2-Hop progressive disclosure (`references/*.md`), explicit-only restraint (12 skills quarantined), non-clinical & VAK guardrails, zero Domain-20 leakage | `unit-architect`, `inclusion-access-partner`, `curriculum-panel-reviewer`, `pathway-orchestrator` |

### Band A — Modular Educator Packs (Optional Scoped Installs)

| Plugin ID | Name | Skills | What It Covers | Custom Agent |
|---|---|---:|---|---|
| **`edu-core`** | **Classroom Teaching & Assessment** *(Start Here)* | 26 | Backwards design, marking rubrics, assessment validity, explicit instruction, cognitive load, spacing, retrieval practice *(100% Strong/Moderate evidence)* | `unit-architect` |
| **`edu-literacy`** | **Literacy, EAL & Classroom Discourse** | 17 | All-subject classroom questioning, hinge questions, Socratic seminars, disciplinary writing & lab reports, reading, media literacy, EAL vocabulary & sentence frames | — |
| **`edu-inclusion`** | **Inclusion, Wellbeing & Self-Regulation** | 20 | UDL barrier audits & options, classroom belonging, motivation diagnostics, restorative & trauma-informed routines *(non-clinical)*, SRL scaffolds | `inclusion-access-partner` |
| **`edu-ai`** | **AI Literacy & AI Learning Design** | 21 | Component-level AI assignment policies, hallucination audits, adaptive hints, digital worked examples, AI feedback & tutoring design | — |
| **`edu-experiential`** | **Global, Nature & Montessori Pedagogy** | 19 | Variation theory, CPA maths, culturally responsive & phenomenon-based units, outdoor/ecological inquiry, Reggio & Montessori | — |
| **`edu-leadership`** | **Leadership, PD & Curriculum Alignment** | 14 | Active staff PD workshops, non-judgemental observation & coaching, Lesson Study, statutory coverage audits, crosswalks, KUD charts, wellbeing/SEL-calibrated 7-role `panel-review` | `curriculum-panel-reviewer` |
| **`edu-history`** | **Historical Thinking & Primary Sources** | 10 | Central historical questions, primary-source curation & adaptation, sourcing, corroboration, contextualisation, document-based lessons | — |
| **`edu-systems`** | **Systems, Orchestrators & Original Frameworks** *(Opt-In)* | 25 | Systems icebergs, mental models, SEEDS regenerative inquiry, H3Uni Three Horizons, Manning competency bands/rubrics & 5 pathway orchestrators *(Original practitioner & Emerging)* | `pathway-orchestrator` |

### Band B — Standalone Learner Mode (Domain 20, 13 Skills)

| Plugin ID | Name | Skills | What It Covers | Custom Agent |
|---|---|---:|---|---|
| **`edu-student`** | **Student Study Coach (Learner Mode)** | 13 | Live study coaching: retrieve-first gates, explain-first checks, progressive hints, confidence calibration, teach-back & unassisted checks *(inverted warm-cream & teal icon)* | `study-coach` |

> **The Two-Room Rule (Important):** Never install `edu-student` alongside Educator plugins (`edu-core`, `edu-inclusion`, etc.) in the same workspace. Educator plugins reduce teacher prep load by drafting plans and rubrics; `edu-student` protects desirable difficulty by asking learners to recall and explain before getting hints. Keep a **Prep Workspace** for Educator plugins and a separate **Study Room Workspace** containing *only* `edu-student`.

> **Choosing Between Curriculum & Assessment Packs:**
> - **Everyday unit plans, marking rubrics & validity checks** → **`edu-core`** (includes unit-level KUD routing)
> - **Statutory coverage audits, crosswalks, multi-band KUD charts, PD & coaching** → **`edu-leadership`** *(note: its explicit-only `panel-review` is calibrated for wellbeing/SEL — adapt roles for other subjects)*
> - **Manning competency bands, single-point/5-level rubrics & multi-pathway menus** → **`edu-systems`** *(opt-in Original practitioner & Emerging frameworks)*

### Quick Persona Picker (If Choosing Optional Modular Packs)

Most educators can skip this table and simply install **`educator-toolkit`** (which covers all 8 specialties in one lightweight install). If your team prefers installing smaller single-subject modular packs instead, use this guide:

| Your Role | Start With (Day 1) | Optional Add-Ons (Pick 1–2) | Keep Separate |
|---|---|---|---|
| **K–12 Classroom Teacher (Any Subject)** | `edu-core` | `edu-inclusion`, `edu-literacy` *(hinge questions, writing & EAL)*, or `edu-history` | `edu-student` |
| **University Lecturer / Professor** | `edu-core` | `edu-ai`, `edu-literacy` | `edu-student` |
| **Curriculum & Assessment Lead** | `edu-leadership` | `edu-core`, `edu-systems` *(opt-in)* | `edu-student` |
| **School Leader / PD Lead / Coach** | `edu-leadership` | `edu-inclusion` *(or `edu-experiential` + `edu-systems` for alternative/international schools)* | `edu-student` |
| **Student / Study-Mode Sandbox** | `edu-student` *(ONLY)* | None in learner workspace | All Band A educator packs |
| **EdTech / AI Learning Engineer** | `edu-ai` | `edu-core` *(inspect `edu-student` in a separate sandbox)* | — |

---

## How to Install (Point-and-Click First)

All plugins run locally with zero external server, account, or API key. Start with **`educator-toolkit`** below, or replace it with any modular pack ID (such as `edu-core`) or standalone `edu-student` in a separate learner workspace.

### 1. Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Toggle **`educator-toolkit`** ON (or pick `edu-core` + 1–2 modular packs for a scoped setup). Leave `edu-student` OFF in teacher workspaces; enable `edu-student` alone inside a separate *Study Coach* workspace.
3. Alternatively, download a plugin `.zip` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin** in Claude Desktop / CoWork.

### 2. Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once listed, or open the Antigravity terminal and paste this single line, then open **Customizations → Installed** to launch the starter prompts:
  ```bash
  agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/educator-toolkit
  ```
- **From a local clone or Release ZIP:** `agy plugin install ./plugins/educator-toolkit` (or pass any `<pack>-<tag>.zip` downloaded from GitHub Releases).

### 3. OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`educator-toolkit`**, and start a new session.
- **Codex CLI (optional):**
  ```bash
  codex plugin marketplace add GarethManning/education-agent-skills
  codex plugin add educator-toolkit@education-agent-skills
  ```
  Start a new session after installing or updating. Full Codex details (including local clone setup and `$skill` explicit invocation): [docs/CODEX.md](CODEX.md).

### 4. Claude Code (Command Line)

```text
/plugin install educator-toolkit --marketplace GarethManning/education-agent-skills
```

To fetch only one plugin in a lightweight sparse checkout:

```bash
claude plugin marketplace add GarethManning/education-agent-skills --sparse .claude-plugin plugins/educator-toolkit
```

---

## On-Demand (Explicit-Only) Skills

Twelve specialised skills do not auto-trigger during routine chats so they never derail everyday planning. Ask for them explicitly by name — or invoke `/<plugin>:<skill>` in Claude Code or `$<skill>` in Codex:

- **`edu-core` (1):** `formative-assessment-technique-selector`
- **`edu-ai` (2):** `cognitive-tutoring-architecture-designer`, `individual-spacing-algorithm-explainer`
- **`edu-leadership` (1):** `panel-review` *(calibrated for wellbeing/SEL — adapt roles for other subjects)*
- **`edu-systems` (8):** `coherent-rubric-logic-builder`, `developmental-band-system-designer`, `developmental-progression-synthesis`, `dispositional-knowledge-assessment-designer`, `learning-target-authoring-guide`, `seeds-regenerative-inquiry-cycle`, `self-determined-project-design-protocol`, `single-point-rubric-designer`

Claude Code and Claude enforce this natively via `disable-model-invocation: true`; Codex enforces it natively via `agents/openai.yaml`; Antigravity enforces it through pack quarantine plus explicit-only guardrails in those 4 packs' `rules/AGENTS.md`.

---

## Maintainer Workflow, Verification & Publishing

All files under `plugins/`, `.claude-plugin/marketplace.json`, and `.agents/plugins/marketplace.json` are generated deterministically from `plugin-catalog.json`, `plugin-src/`, and canonical `skills/`. Never hand-edit files inside `plugins/`.

```bash
# Regenerate icons (only when changing icon geometry/palette)
python3 scripts/generate-icons.py

# Rebuild all 11 plugins + root marketplace manifests
python3 scripts/build-plugins.py

# Verify zero drift (runs in CI)
python3 scripts/build-plugins.py --check

# Run full local multi-platform verification (agy, claude directory, isolated codex, unittest)
bash scripts/verify-plugins-local.sh
```

- **24 KB Antigravity body compliance:** Antigravity caps inline `SKILL.md` bodies at 24,000 bytes. `scripts/build-plugins.py` automatically and losslessly moves worked examples, evidence essays, or extended prompt templates for oversized skills into `references/*.md` with explicit read pointers inside `plugins/` (preserving 100% of canonical prose and keeping `Known Limitations` inline while leaving canonical `skills/` untouched).
- **Public directory submission:** Every plugin under `plugins/<pack>/` passes `claude plugin validate plugins/<pack> --profile directory --strict` and `agy plugin validate plugins/<pack> --strict` with zero errors and zero warnings (1024×1024 square PNG icons, SPDX `CC-BY-SA-4.0`, ≥40-word storefront READMEs). Submit **`educator-toolkit`** (primary educator front door) and **`edu-student`** (standalone student mode) first via `claude.ai/directory/manage` and the Antigravity Marketplace submission workflow, optionally followed by the 8 modular packs.
- **Release ZIPs & Antigravity catalog:** `python3 scripts/build-plugins.py --dist-releases --tag <vX.Y.Z>` creates deterministic ZIP archives plus `dist/releases/antigravity-marketplace.json` and `SHA256SUMS.txt` ready for GitHub Release upload.
- **Optional Phase-2 MCP roadmap:** All 9 modular plugins stay zero-runtime pure markdown. If `mcp-server/` is later published to npm for power users wanting on-demand search across all 165 skills, expose a `--mode=discovery` 5-meta-tool mode (`list_skills` summary, `find_skills`, word-boundary `suggest_skills` including 2-letter acronyms like `ai`, `get_skill_details`, and `run_skill` with `user_confirmed` gating for explicit-only skills) instead of registering 157 tools in `tools/list`.
