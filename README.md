<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme-mark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme-mark-light.svg">
    <img alt="Education Agent Skills mark" src="assets/readme-mark-light.svg" width="44">
  </picture>
</p>

# Education Agent Skills Library

[![Skills](https://img.shields.io/badge/skills-165-blue)](https://github.com/GarethManning/education-agent-skills)
[![Plugin](https://img.shields.io/badge/flagship%20plugin-educator--toolkit%20v3.2.0-1B2B44)](https://github.com/GarethManning/education-agent-skills/releases/tag/v3.2.0)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Last Commit](https://img.shields.io/github/last-commit/GarethManning/education-agent-skills)](https://github.com/GarethManning/education-agent-skills/commits/main)

**An open-source library of 165 research-grounded education skills across 20 domains — available as ready-to-install plugins, portable Agent Skills folders, one-line CLI installs, local MCP, or copy-paste prompts.**

Free (**CC BY-SA 4.0**) and running **100% locally on your own AI account**, with zero external servers, subscriptions, or student data collection. Built by [Gareth Manning](https://www.garethmanning.com).

---

## Choose How You Want to Use the Library

| Option | Included | Fastest Way to Start |
|---|---|---|
| **Educator Plugin** *(Best for Teachers & Leaders)* | **152 educator skills** (Domains 1–19) via 8 lightweight routers (~520 tokens) + 4 specialist agents | Install **`educator-toolkit`** in Claude, Antigravity, or Codex — or download [`educator-toolkit-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/educator-toolkit-v3.2.0.zip) |
| **All 165 Skills via CLI** (`skills.sh`) | **All 165 skills** (Domains 1–20; pick individual skills or `--all`) | `npx skills add GarethManning/education-agent-skills` |
| **All 165 Skills as ZIP** | **All 165 skills** (Domains 1–20) as portable standard folders or a complete plugin bundle | [Portable Agent Skills ZIP (`skills-ref` verified)](https://github.com/GarethManning/education-agent-skills/releases/download/v3.1.0/education-agent-skills-portable-v3.1.0.zip) · [Complete Bundle ZIP (`v3.2.0`)](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/education-agent-skills-v3.2.0.zip) |
| **Student Study Coach** *(Separate Learner Mode)* | **13 student-facing skills** (Domain 20), isolated from teacher tools | Install **`edu-student`** alone in a learner workspace — or download [`edu-student-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/edu-student-v3.2.0.zip) |
| **Zero-Setup / Hermes / Local MCP** | **All 165 skills** in any AI chat, Hermes Agent, or local Claude Desktop MCP | Copy any prompt from [`skills/`](skills/) · [See all install steps below](#install--download) |

---

## Flagship Plugin: `educator-toolkit` (152 Educator Skills, ~520 Tokens)

Loading 152 full guides into an AI chat at once fills short-term memory and causes clients to quietly drop skills. Instead, **`educator-toolkit`** works like a **filing cabinet with 8 labelled drawers** covering Domains 1–19 (while keeping Domain 20 student coaching separate in `edu-student`):

- **Tiny startup footprint (~520 tokens):** Loads only 8 specialty routers (*Classroom Teaching & Assessment · Literacy, EAL & Discourse · Inclusion, Wellbeing & SRL · AI Literacy & Learning Design · Global, Nature & Montessori · Leadership, PD & Alignment · Historical Thinking & Primary Sources · Systems & Original Frameworks*) and reads the exact guide(s) from `references/` only when needed.
- **Built-in Red-Pen Self-Audit:** Enacts the learning science it cites (e.g. putting explicit worked examples in the first 10–15 minutes for novices), keeps single lessons, audits, and 30-minute PD crisp (~550–900 words), avoids contradictory flattery on flawed plans, and sanity-checks MCQs, maths/science keys, group roles, and timings.
- **Live public-archive primary sources:** When web search is enabled in your AI client, searches reputable archives (Imperial War Museum, UK National Archives, Library of Congress, Digital Inquiry Group) for real verifiable excerpts and URLs — never fabricating quotes, and naming the archive collection cleanly when offline.
- **Classroom slides & printable graphic organisers:** Uses your client's native Artifact, `.pptx`/`.docx`, Google Slides, or printable HTML output — keeping slides clean (≤30 words/slide, full teacher talk in Speaker Notes) and student handouts airy, print-ready, and separated from `Do Not Print` answer keys.
- **Pedagogical & safeguarding guardrails:** Rejects pseudoscience (VAK/Learning Styles, Left/Right-Brain grouping, Dale's 10/20/75 Pyramid, coloured-overlay dyslexia myths), never diagnoses ADHD/dyslexia/autism/trauma or delays SENCO/IEP/safeguarding referrals, flags student PII, and quarantines 12 specialised workflows as explicit-only.

> **Measured quality:** In untruncated blind stress tests across 5 high-friction educator scenarios, **`educator-toolkit`** swept **10/10 #1 rankings** across two independent model families (OpenAI Codex and Gemini). See [Red-Team Audit (29 Nov 2026)](docs/audits/educator-toolkit-redteam-2026-11-29.md) and [Suite vs. Modular Eval (25 Nov 2026)](docs/audits/master-suite-eval-2026-11-25.md).

---

## Install & Download

All methods run locally on your own AI account; nothing from earlier releases has been deprecated.

- **Claude Desktop & CoWork:** Open **Plugins → Add from GitHub**, paste `https://github.com/GarethManning/education-agent-skills`, and enable **`educator-toolkit`** — or upload any `.zip` from the [v3.2.0 Release](https://github.com/GarethManning/education-agent-skills/releases/tag/v3.2.0).
- **Claude Code:**
  ```text
  /plugin install educator-toolkit --marketplace GarethManning/education-agent-skills
  ```
- **Google Antigravity:**
  ```bash
  agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/educator-toolkit
  ```
- **OpenAI Codex:** Add `GarethManning/education-agent-skills` in the Codex App Marketplace, or run:
  ```bash
  codex plugin marketplace add GarethManning/education-agent-skills
  codex plugin add educator-toolkit@education-agent-skills
  ```
  Start a new session after installing ([docs/CODEX.md](docs/CODEX.md)).
- **Any Agent Skills client (`skills.sh` CLI — all 165 skills):**
  ```bash
  npx skills add GarethManning/education-agent-skills
  ```
- **Manual copy-paste (any AI chat):** Open any `skills/<domain>/<skill-name>/SKILL.md`, copy the prompt section, and paste it with your subject, age group, and context.
- **Hermes Agent:** `hermes skills tap add GarethManning/education-agent-skills` ([docs/HERMES.md](docs/HERMES.md)).
- **Local MCP Server (optional):** Local stdio or self-hosted Streamable HTTP via [`mcp-server/README.md`](mcp-server/README.md). *(The former library-operated public MCP endpoint retired in v3.1.0.)*

<details>
<summary><strong>Optional single-subject packs, standalone Student Study Coach & complete 165-skill bundle</strong></summary>

- **8 optional modular educator packs** (for strict single-domain scoping): `edu-core` (26), `edu-literacy` (17), `edu-inclusion` (20), `edu-ai` (21), `edu-experiential` (19), `edu-leadership` (14), `edu-history` (10), and `edu-systems` (25, opt-in Original/Emerging frameworks).
- **Standalone Student Study Coach (`edu-student`, 13 Domain-20 skills):** Keep strictly separate from teacher plugins (**The Two-Room Rule** — install `edu-student` alone in a dedicated learner workspace).
- **Complete 165-skill bundle (`education-agent-skills`):** Retained for full v3.1.0 backwards compatibility and offline mirrors.

Full breakdown, persona picker, and maintainer workflow: [docs/PLUGINS.md](docs/PLUGINS.md).

</details>

---

## Try It With a Real Prompt

- **Term plan & rubrics:** *"Build a 12-week Grade 10 Public Forum Debate term plan (2 × 90 min/week, 20 students) with heavy modelling, slow-motion debates, integrated research skills, at least 2 formal debates per student, and rubrics for research, argumentation, and speaking."*
- **Slides & graphic organiser:** *"Create a Mayer-grounded classroom slide deck (≤30 words/slide, teacher talk in Speaker Notes) and a 1-page printable student graphic organiser for teaching how to build a debate contention."*
- **Candid lesson audit:** *"Here is my real Year 8 History lesson plan [paste text]. Don't flatter me — catch factual, historical-thinking, and timing weaknesses, find a real public-archive primary source, and give me an upgraded 50-minute plan I can teach tomorrow."*
- **Zero-prep differentiation:** *"I'm an exhausted Year 5 teacher with 28 kids (6 EAL beginners, 3 dyslexic readers, 4 high-attainers) and 20 minutes before lunch. Give me a ready-to-teach 45-minute science lesson on states of matter without making me prep 4 different worksheets."*

> **Honest note on impact:** AI drafts are starting points for professional educator judgement, not empirically validated classroom interventions. Always give generated plans, citations, and answer keys a quick 2-minute check before teaching.

---

## Why This Exists & Evidence Standards

Most AI education tools scale convention and habit — learning styles, passive worksheets, and generic lesson templates. This library exists for **teachers, university lecturers, curriculum designers, school leaders, and EdTech builders** who want AI anchored in named learning science while staying transparent about its limits.

- **Explicit exclusions:** Unsupported frameworks (Learning Styles/VAK, Dale's Pyramid, Brain Gym, Left/Right-Brain claims) are excluded and documented in [EXCLUSIONS.md](docs/EXCLUSIONS.md).
- **Transparent evidence ratings:** Every skill carries a rating — **Strong** (consistent meta-analyses/systematic reviews), **Moderate** (solid experimental evidence with contextual variation), **Emerging** (promising early research), or **Original** (Domain-15 practitioner frameworks, clearly labelled and never claimed as research-validated). See [SKILL_QUALITY.md](docs/SKILL_QUALITY.md).

---

## The 20 Domains (165 Skills)

> **Domains 1–19 (152 skills)** are educator- and designer-facing (plans, rubrics, audits, scaffolds). **Domain 20 (13 skills)** is learner-facing for live study coaching — see [skills/student-learning/](skills/student-learning/).

| # | Domain | Skills | Focus |
|---|--------|--------|-------|
| 1 | **Memory & Learning Science** | 8 | Retrieval practice, spacing, interleaving, cognitive load, dual coding, elaborative interrogation, feedback |
| 2 | **Self-Regulated Learning & Metacognition** | 5 | Self-regulation scaffolds, metacognitive prompts, goal-setting, study strategy selection, error analysis |
| 3 | **Explicit & Direct Instruction** | 5 | Gradual release sequences, checking for understanding, lesson openings, think-alouds, practice design |
| 4 | **Questioning, Discussion & Dialogue** | 5 | Socratic questioning, discussion protocols, dialogic teaching moves, hinge questions |
| 5 | **Literacy, Writing & Critical Thinking** | 7 | Argument structure, disciplinary writing, reading comprehension, source evaluation, text complexity, media literacy, critical thinking |
| 6 | **EAL/D & Language Development** | 5 | Language demand analysis, vocabulary tiering, scaffolded task modification, sentence frames, sheltered instruction |
| 7 | **Curriculum Design & Assessment** | 13 | Backwards design, competency unpacking, rubric generation, assessment validity, formative assessment, differentiation, gap analysis, learning progressions, PBL, threshold concepts |
| 8 | **Wellbeing, Motivation & Student Agency** | 12 | Motivation diagnostics, self-efficacy, wellbeing-learning connections, agency scaffolds, belonging, restorative & trauma-informed routines |
| 9 | **Professional Learning & Teacher Development** | 10 | Lesson observation, reflective practice, active PD design, coaching, Lesson Study, data interpretation |
| 10 | **Global & Cross-Cultural Pedagogies** | 9 | Variation theory, CPA sequences, phenomenon-based learning, culturally responsive teaching, Ubuntu, place-based inquiry, Reggio documentation |
| 11 | **Environmental & Experiential Learning** | 6 | Outdoor learning, biophilic design, ecological inquiry, experiential learning cycles, service learning |
| 12 | **AI Learning Science** | 14 | Adaptive hints, erroneous examples, digital worked examples, spacing algorithms, AI feedback, tutoring dialogue, productive failure |
| 13 | **AI Literacy** | 7 | AI output auditing, hallucination fact-checking, prompt literacy, learning boundary mapping, disciplinary AI reliability |
| 14 | **Montessori & Alternative Approaches** | 4 | Three-part lessons, prepared environment design, mixed-age learning, uninterrupted work cycles |
| 15 | **Original Frameworks** | 17 | SEEDS regenerative inquiry, H3Uni systems methods, Manning developmental bands/rubrics, 5 two-phase composite orchestrators |
| 16 | **Curriculum Alignment** | 4 | Coverage audit, KUD chart authoring, developmental band translation, scope and sequence |
| 17 | **Historical Thinking** | 10 | Sourcing, close reading, contextualisation, corroboration, document-based lessons, primary-source curation & adaptation |
| 18 | **Systems Thinking** | 8 | Systems awareness iceberg, hexagon complexity mapper, leverage design, mental models, agency circles, ladder of inference |
| 19 | **Inclusive Design** | 3 | UDL lesson auditing, flexible options across engagement/representation/action, proactive barrier anticipation |
| 20 | **Student-Facing Learning Skills** | 13 | Retrieve-first gate, explain-first interrogator, progressive hint ladder, confidence calibration, error diagnosis, transfer bridge, teach-back, unassisted checkpoint |

---

## For Developers & Contributors

- **Canonical vs. Portable Agent Skills:** `skills/<domain>/<skill-name>/` holds typed YAML headers, evidence metadata, and chaining schemas for plugins and MCP (`registry.json`); `dist/agent-skills/` exports the strict portable profile (**165/165 passing `skills-ref` 0.1.0**, pinned to upstream commit `69ef37e9424c0a7ea9dd2293b559e43ec8176379` — [verification receipt](docs/audits/agent-skills-build-verification-2026-10-22.md)). Details: [docs/AGENT_SKILLS.md](docs/AGENT_SKILLS.md) · [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- **Local MCP Server:** Exposes 157 tools (153 auto-invocable skills + 4 discovery tools) and all 165 prompts over local stdio or self-hosted HTTP ([`mcp-server/`](mcp-server/)).
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md). After editing any canonical skill, regenerate `registry.json`, `mcp-server/src/skills.json`, and `plugins/` via `python3 scripts/build-plugins.py`.

---

## Author, Feedback & Licence

Built by **[Gareth Manning](https://www.garethmanning.com)** — educator, curriculum designer, and learning systems designer (20 years of international education experience across 27 countries).

- Portfolio: [garethmanning.com](https://www.garethmanning.com)
- Writing: [Substack](https://substack.com/@garethmanning) · [LinkedIn](https://www.linkedin.com/in/gareth-manning-a404b387/) · [X](https://x.com/worldteacherman)
- Feedback & bugs: gareth.manning@gmail.com or open a [GitHub Issue / PR](https://github.com/GarethManning/education-agent-skills/issues)

Licensed under **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)** — open, forkable, share alike. See [LICENSE](LICENSE).
