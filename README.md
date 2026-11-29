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

**An open-source library of 165 research-grounded education skills across 20 domains — available as ready-to-install plugins, portable Agent Skills folders, one-line CLI installs, local MCP, or simple copy-paste prompts.**

Free, open-source (**CC BY-SA 4.0**), and running **100% locally on your own AI account** with zero external servers, subscriptions, or student data collection.

### Choose How You Want to Use the Library

| How You Want to Use It | What's Included | Fastest Way to Start |
|---|---|---|
| **Educator Plugin (Recommended for Teachers & Leaders)** | **152 educator skills** (Domains 1–19) behind 8 lightweight routers (~520 tokens) + 4 specialist agents | Install **`educator-toolkit`** in Claude, Antigravity, or Codex — or [download `educator-toolkit-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/educator-toolkit-v3.2.0.zip) |
| **All 165 Skills via CLI (`skills.sh` — 29K+ installs)** | **All 165 skills** (Domains 1–20, pick individual skills or `--all`) | Run `npx skills add GarethManning/education-agent-skills` |
| **All 165 Skills as Portable ZIP or Complete Bundle** | **All 165 skills** (Domains 1–20, standard `SKILL.md` folders or full plugin bundle) | Download [Portable Agent Skills ZIP (165 skills)](https://github.com/GarethManning/education-agent-skills/releases/download/v3.1.0/education-agent-skills-portable-v3.1.0.zip) or [Complete Plugin Bundle ZIP (`v3.2.0`)](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/education-agent-skills-v3.2.0.zip) |
| **Student Study Coach (Separate Learner Mode)** | **13 student-facing skills** (Domain 20) kept isolated from teacher tools | Install **`edu-student`** alone in a learner workspace — or [download `edu-student-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/edu-student-v3.2.0.zip) |
| **Zero-Setup Copy & Paste / Hermes / Local MCP** | **All 165 skills** in any AI chat, Hermes Agent, or local Claude Desktop MCP | Browse [`skills/`](skills/) directly · [All install methods below](#install-in-60-seconds) |

- **Jump to full download & install steps →** [Install in 60 Seconds](#install-in-60-seconds)
- **See real classroom outputs →** [Try It With a Real Prompt](#try-it-with-a-real-prompt)
- **Browse all 20 domains (165 skills) →** [The 20 Domains](#the-20-domains)

---

## Flagship Plugin: `educator-toolkit` (152 Educator Skills in 1 Lightweight Install)

For most K–12 teachers, university lecturers, curriculum leads, and school leaders, **`educator-toolkit`** is the easiest way to use Domains 1–19 without overflowing your AI's context window (while keeping Domain 20 student coaching separate in `edu-student`).

Instead of dumping 152 long guides into your AI chat at once (which slows models down and causes clients to quietly drop skills), **`educator-toolkit`** works like a **filing cabinet with 8 labelled drawers**:

1. **Tiny startup footprint (~520 tokens):** Your AI loads only 8 short specialty drawers (*Classroom Teaching & Assessment · Literacy, EAL & Discourse · Inclusion, Wellbeing & SRL · AI Literacy & Learning Design · Global, Nature & Montessori · Leadership, PD & Alignment · Historical Thinking & Primary Sources · Systems & Original Frameworks*).
2. **Reads the full guide only when needed:** Ask in plain English — even across multiple subjects at once (e.g., a 12-week debate term plan with rubrics, or a Year 8 science lesson + UDL barrier audit + EAL sentence frames). Your AI opens only the exact research-grounded guide(s) it needs from `references/` and leaves the other 150 closed.
3. **Built-in Red-Pen Self-Audit & Monday-morning craft:**
   - **Walks the talk:** Enacts the learning science it cites (for example, putting explicit worked examples in the first 10–15 minutes for novices rather than hiding them at the end of a lesson) and keeps single lessons, audits, and 30-minute PD crisp and scannable (~550–900 words).
   - **Live primary-source search (no fabricated quotes):** When web search is enabled in your AI client, actively retrieves real, verifiable public-archive primary sources and URLs (Imperial War Museum, UK National Archives, Library of Congress, Digital Inquiry Group) — and falls back cleanly to naming the archive collection when offline.
   - **Mayer/UDL classroom slides & printable graphic organisers:** Uses your AI client's native Artifact, `.pptx`/`.docx`, Google Slides, or printable HTML output — keeping slides clean (≤30 words/slide with full teacher talk in Speaker Notes) and keeping student handouts airy, print-ready, and strictly separated from `Do Not Print` answer keys.
   - **Pedagogical & safeguarding guardrails:** Refuses pseudoscience (Learning Styles/VAK, Left/Right-Brain grouping, Dale's 10/20/75 Pyramid, coloured-overlay dyslexia myths), never diagnoses ADHD/dyslexia/autism/trauma or delays SENCO/IEP/safeguarding referrals, flags identifiable student PII, and keeps 12 specialised workflows explicit-only unless you ask for them.

> **Measured quality (independent cross-model blind test):** In untruncated head-to-head stress tests across 5 high-friction teacher scenarios (disguised neuromyths, novice discovery traps, flawed History lesson audits, university AI-detector panics, and zero-prep differentiation), **`educator-toolkit`** swept **10/10 blind #1 rankings** across two independent model families (OpenAI Codex and Gemini). Full evidence & honest limits: [Red-Team Audit (29 Nov 2026)](docs/audits/educator-toolkit-redteam-2026-11-29.md) · [Suite vs. Modular Eval (25 Nov 2026)](docs/audits/master-suite-eval-2026-11-25.md).

---

## Install in 60 Seconds

All plugins are free, open-source (**CC BY-SA 4.0**), and run locally using **your own AI subscription or tokens**. Nothing you previously used is deprecated — manual copy-paste, the portable Agent Skills ZIP, Hermes, local MCP, and the original 165-skill `education-agent-skills` bundle all continue working unchanged.

### 1. Direct ZIP Downloads (Pick What You Need)

- **Flagship Educator Plugin (152 educator skills, Domains 1–19):** Download [`educator-toolkit-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/educator-toolkit-v3.2.0.zip) — ready to upload in Claude Desktop / CoWork or install in Antigravity (`agy plugin install ./educator-toolkit-v3.2.0.zip`).
- **All 165 Skills — Portable Agent Skills ZIP (Domains 1–20, `skills-ref` verified):** Download [`education-agent-skills-portable-v3.1.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.1.0/education-agent-skills-portable-v3.1.0.zip) — extract and copy any or all 165 standard `SKILL.md` folders into any Agent Skills-compatible client.
- **All 165 Skills — Complete Plugin Bundle (Domains 1–20, v3.1.0 compatibility):** Download [`education-agent-skills-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/education-agent-skills-v3.2.0.zip) (or browse all 11 ZIPs on the [v3.2.0 GitHub Release page](https://github.com/GarethManning/education-agent-skills/releases/tag/v3.2.0)).
- **Standalone Student Study Coach (13 Domain-20 skills, separate learner workspace):** Download [`edu-student-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/edu-student-v3.2.0.zip).

### 2. Claude (Desktop / CoWork) & Claude Code

- **Claude Desktop & CoWork (point-and-click):** Open **Plugins → Add from GitHub**, paste `https://github.com/GarethManning/education-agent-skills`, and toggle **`educator-toolkit`** ON. Or click **Upload plugin** and select [`educator-toolkit-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/educator-toolkit-v3.2.0.zip).
- **Claude Code (command line):**
  ```text
  /plugin install educator-toolkit --marketplace GarethManning/education-agent-skills
  ```
- **Claude Desktop (optional local MCP):** Follow [mcp-server/README.md](mcp-server/README.md) for local stdio or self-hosted HTTP. *(The former public MCP endpoint retired in v3.1.0.)*

### 3. Google Antigravity (App, IDE & CLI)

- **One-line install** (then open **Customizations → Installed**):
  ```bash
  agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/educator-toolkit
  ```
- Or download [`educator-toolkit-v3.2.0.zip`](https://github.com/GarethManning/education-agent-skills/releases/download/v3.2.0/educator-toolkit-v3.2.0.zip) and run `agy plugin install ./educator-toolkit-v3.2.0.zip`.

### 4. OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`educator-toolkit`**, and start a new session.
- **Codex CLI:**
  ```bash
  codex plugin marketplace add GarethManning/education-agent-skills
  codex plugin add educator-toolkit@education-agent-skills
  ```
  Start a new session after installing or updating. Full Codex guide: [docs/CODEX.md](docs/CODEX.md).

### 5. Universal Agent Skills CLI, Manual Copy-Paste, Hermes & Portable ZIP

- **Any Agent Skills client (`skills.sh` CLI):**
  ```bash
  npx skills add GarethManning/education-agent-skills
  ```
- **Manual (zero setup, any AI chat):** Open any skill under `skills/<domain>/<skill-name>/SKILL.md`, copy the prompt section, and paste it into any AI chat with your subject, age group, and context.
- **Hermes Agent:** `hermes skills tap add GarethManning/education-agent-skills` ([docs/HERMES.md](docs/HERMES.md)).
- **Portable Agent Skills ZIP:** Download the [portable ZIP](https://github.com/GarethManning/education-agent-skills/releases/download/v3.1.0/education-agent-skills-portable-v3.1.0.zip) verified against the official [Agent Skills](https://agentskills.io/home) validator (`skills-ref` 0.1.0), or build it locally ([docs/AGENT_SKILLS.md](docs/AGENT_SKILLS.md#generate-the-portable-edition)).

<details>
<summary><strong>Need optional single-subject packs, standalone Student Study Coach, or the original 165-skill bundle?</strong></summary>

Everything remains available alongside `educator-toolkit` — nothing has been removed or deprecated:

- **8 optional modular educator packs** (for schools wanting strict single-domain scoping): `edu-core` (26), `edu-literacy` (17), `edu-inclusion` (20), `edu-ai` (21), `edu-experiential` (19), `edu-leadership` (14), `edu-history` (10), and `edu-systems` (25, opt-in Original/Emerging frameworks).
- **Standalone Student Study Coach (`edu-student`, 13 Domain-20 skills):** Kept strictly separate from `educator-toolkit` (**The Two-Room Rule** — never install `edu-student` in the same workspace as teacher plugins; use a dedicated learner workspace if testing study mode alongside or instead of built-in platform Study/Learning modes).
- **Complete 165-skill compatibility bundle (`education-agent-skills`):** Retained for full backwards compatibility with v3.1.0 installs and offline mirrors.

Full plugin breakdown, persona picker, and maintainer commands: [docs/PLUGINS.md](docs/PLUGINS.md).

</details>

---

## Try It With a Real Prompt

Install **`educator-toolkit`** and talk to your AI in plain English — paste in your own lesson plan, unit outline, rubric, or curriculum draft:

- **Design a full term with rubrics:** *"Build a 12-week Grade 10 Public Forum Debate term plan (2 × 90 min/week, 20 students) with heavy modelling, slow-motion debates, integrated research skills, at least 2 formal debates per student, and rubrics for research, argumentation, and speaking."*
- **Generate classroom slides & a printable graphic organiser:** *"Build a Mayer-grounded classroom slide deck (≤30 words per slide, teacher talk in Speaker Notes) and a 1-page printable student graphic organiser for teaching how to build a debate contention."*
- **Audit a real lesson honestly:** *"Here is my real Year 8 History lesson plan [paste text]. Don't flatter me — catch factual, historical-thinking, and timing weaknesses, find a real public-archive primary source, and give me an upgraded 50-minute plan I can teach tomorrow."*
- **Zero-prep differentiation:** *"I'm an exhausted Year 5 teacher with 28 kids (6 EAL beginners, 3 dyslexic readers, 4 high-attainers) and 20 minutes before lunch. Give me a ready-to-teach 45-minute science lesson on states of matter without making me prep 4 different worksheets."*

> **Honest note on impact:** AI drafts are starting points for professional educator judgement, not empirically validated classroom interventions. Always give any generated lesson, citation, or answer key a quick 2-minute educator check before stepping into class. See [Red-Team Audit (29 Nov 2026)](docs/audits/educator-toolkit-redteam-2026-11-29.md) and [Suite vs. Modular Eval (25 Nov 2026)](docs/audits/master-suite-eval-2026-11-25.md) for measured results and limits.

---

## Feedback & Contributions

I'd love to hear your thoughts. If you have suggestions, find bugs, or want to contribute:

- Email: gareth.manning@gmail.com
- X: https://x.com/worldteacherman
- LinkedIn: https://www.linkedin.com/in/gareth-manning-a404b387/
- Open a Pull Request or Issue on GitHub

---

## Who This Is For

- **Classroom teachers** who want evidence-based lesson and assessment design without hours of research
- **University lecturers and professors** who received little or no teacher training and want practical, research-grounded support for their teaching
- **Curriculum designers and heads of learning** building programmes, units, and assessments
- **School leaders in innovative and alternative education contexts** — international schools, Montessori, project-based, democratic and nature-based schools
- **Innovators reimagining education** — people building new school models, alternative programmes, and next-generation learning environments. Evidence-based constraints don't limit creative redesign of education; they deepen it.
- **EdTech developers and AI builders** who need a structured, programmatically accessible education knowledge layer
- **Education researchers** interested in how evidence translates into AI-mediated practice

---

## Why This Exists

AI is arriving in education fast. Whether it improves learning outcomes or simply scales mediocre practice depends almost entirely on what it is built on.

Most AI education tools are built on convention, habit, and assumption — on what educators have always done, rather than on what the research says actually works. Learning styles. Rigid lesson structures. Wellbeing programmes disconnected from learning theory. As AI expands in education, so does the risk of scaling ineffective practice.

This library exists to build something different: a credible, rigorous foundation for AI in education. One that is anchored in named research, honest about its limitations, and designed especially for the educators working at the frontier — building the next generation of schools, not optimising existing ones.

The potential is real. Personalised, evidence-grounded learning support at a scale that was never previously possible. But only if what is powering it is the actual evidence.

The benefit is not only personalised learning. It is teaching quality and workload. An educator who would otherwise spend hours researching, designing, and second-guessing gets structured, evidence-grounded support in minutes — which means more time for the parts of teaching that only a human can do.

That is one use case. The same library can power school-wide curriculum audits, personalised professional development pathways for teachers, or orchestrated end-of-term assessment reviews. The skills are the foundation. The architecture below describes the layers that make this possible.

---

## Try It Now

### Manual prompt example (no plugin needed)

Open `skills/memory-learning-science/spaced-practice-scheduler/SKILL.md`, copy the prompt into any AI chat, and provide:

- Topics: Cell structure, Cell transport, Cell division, Enzymes, Biological molecules
- Timeline: 8-week term, starting 3 February
- Lessons per week: 3

Claude returns a complete week-by-week schedule showing when to teach new content and when to revisit previous topics at expanding intervals — with specific retrieval activities for each review slot. Expanding intervals are a practical scheduling heuristic informed by spacing research, including Cepeda et al. (2006), rather than that meta-analysis's exact optimum for this class. Review timing should respond to the retention goal and learner evidence; the skill also offers guidance when review reveals gaps.

---

## What Makes This Different

**Evidence is the filter — including knowing what to exclude.**
Research-grounded skills cite named authors, studies and findings; original practitioner frameworks distinguish their own methods from the research they draw on. Frameworks that lack empirical support — including learning styles, VAK, and other widely-circulated but poorly-evidenced approaches — are not included. The library documents exactly what was excluded and why in [EXCLUSIONS.md](docs/EXCLUSIONS.md). For any school or faculty trying to separate evidence from convention, that document is worth reading on its own.

**Evidence strength is rated transparently.**

| Rating | What it means |
|--------|--------------|
| **Strong** | Multiple meta-analyses or systematic reviews with consistent findings |
| **Moderate** | Solid experimental evidence with some contextual variation |
| **Emerging** | Promising research base with limited replication or practitioner translation |
| **Original** | Practitioner framework; clearly labelled, not claimed as research-backed |

Original frameworks are grouped in Domain 15 and labelled honestly. Existing metadata also records practitioner and legacy evidence labels; these have not been silently mapped to new ratings. The prompts themselves have not been empirically validated as AI interventions. The [quality guide](docs/SKILL_QUALITY.md) explains the review criteria and remaining research limits.

**Built by an educator with 20 years of international school experience.**
The pedagogical judgements embedded in every prompt, every output structure, and every known-limitations section reflect real classroom and curriculum design practice — not a reading of the literature.

**Designed for orchestration from day one.**
YAML schema headers, typed input and output fields, chaining metadata, and composable outputs are built into every skill. This is not a prompt collection with metadata bolted on. It is a skill library engineered for programmatic use.

---

## The 20 Domains

> **Note on Domain 20:** Domains 1–19 are teacher and designer-facing — they generate plans, rubrics, scaffolds, and assessments. Domain 20 is different: these skills run live during a student's study session, shaping how AI responds to a learner in real time. The governing principle is the same across all 20 domains — evidence-grounded — but the user, the output, and the invocation pattern are all different. See [Domain 20 skills](skills/student-learning/) for details.

| # | Domain | Skills | Focus |
|---|--------|--------|-------|
| 1 | **Memory & Learning Science** | 8 | Retrieval practice, spacing, interleaving, cognitive load, dual coding, elaborative interrogation, feedback |
| 2 | **Self-Regulated Learning & Metacognition** | 5 | Self-regulation scaffolds, metacognitive prompts, goal-setting, study strategy selection, error analysis |
| 3 | **Explicit & Direct Instruction** | 5 | Gradual release sequences, checking for understanding, lesson openings, think-alouds, practice design |
| 4 | **Questioning, Discussion & Dialogue** | 5 | Socratic questioning, discussion protocols, dialogic teaching moves, hinge questions |
| 5 | **Literacy, Writing & Critical Thinking** | 7 | Argument structure, disciplinary writing, reading comprehension, source evaluation, text complexity, media literacy, critical thinking |
| 6 | **EAL/D & Language Development** | 5 | Language demand analysis, vocabulary tiering, scaffolded task modification, sentence frames, sheltered instruction |
| 7 | **Curriculum Design & Assessment** | 13 | Backwards design, competency unpacking, rubric generation, assessment validity, formative assessment, differentiation, gap analysis, learning progressions, PBL, threshold concept translation |
| 8 | **Wellbeing, Motivation & Student Agency** | 12 | Motivation diagnostics, self-efficacy, wellbeing-learning connections, agency scaffolds, belonging, and related practices |
| 9 | **Professional Learning & Teacher Development** | 10 | Lesson observation, reflective practice, PD session design, data interpretation, and related practices |
| 10 | **Global & Cross-Cultural Pedagogies** | 9 | Variation theory, CPA sequences, phenomenon-based learning, culturally responsive teaching, Ubuntu, place-based inquiry, Reggio documentation, emergent projects, cross-cultural validity |
| 11 | **Environmental & Experiential Learning** | 6 | Outdoor learning, biophilic design, ecological inquiry, experiential learning cycles, interdisciplinary connections, service learning |
| 12 | **AI Learning Science** | 14 | Adaptive hints, erroneous examples, digital worked examples, spacing algorithms, AI feedback, tutoring dialogue, learning analytics, collaborative learning, cognitive tutoring, self-explanation, metacognitive monitoring, productive failure, worked example transitions, formative assessment loops |
| 13 | **AI Literacy** | 7 | AI output auditing, hallucination fact-checking, prompt literacy, expertise interrogation, learning boundary mapping, AI Socratic dialogue, disciplinary AI reliability |
| 14 | **Montessori & Alternative Evidence-Based Approaches** | 4 | Three-part lessons, prepared environment design, mixed-age learning, uninterrupted work cycles |
| 15 | **Original Frameworks** | 17 | SEEDS regenerative inquiry, H3Uni systems methods (scoping, Three Horizons, dilemma navigation, multi-perspective decision wheel), developmental band systems, learning target authoring, rubric logic, self-determined project design, dispositional assessment, single-point rubrics; composite orchestrators (assessment design, inclusive design, place-based curriculum, regenerative project design, compassionate systems awareness) |
| 16 | **Curriculum Alignment** | 4 | Coverage audit, KUD chart authoring, developmental band translation, scope and sequence |
| 17 | **Historical Thinking** | 10 | Sourcing, close reading, contextualisation, corroboration, document-based lesson design, document set curation, source adaptation, strategy modelling, assessment design, central question evaluation |
| 18 | **Systems Thinking** | 8 | Systems awareness iceberg, aspirational iceberg, hexagon complexity mapper, leverage and response design, mental model mapper, agency circles for systems action, ladder of inference, systems wellbeing impact |
| 19 | **Inclusive Design** | 3 | UDL lesson auditing, options design across engagement/representation/action, proactive barrier anticipation before delivery |
| 20 | **Student-Facing Learning Skills** *(new)* | 13 | Retrieve-first gate, explain-first interrogator, progressive hint ladder, confidence calibration check, stuck & error diagnosis coach, AI claim checker, transfer bridge, teach-back evaluator, productive failure protocol, SRL session wrapper, unassisted evidence checkpoint, weekly agency review, fading manager |

---

## Agent Skills format and verification

Two views serve different clients:

- **Canonical source:** `skills/<domain>/<skill-name>/` retains typed education schemas, evidence metadata and vendor options for the existing plugins and MCP adapter. Its extended frontmatter is not claimed to pass the strict official validator.
- **Portable edition:** `dist/agent-skills/<skill-name>/` uses standard frontmatter, preserves the source body, and stores complete original metadata in `references/education.json`. Complete folders include the licence and local resources/policies.

The [22 October 2026 local verification](docs/audits/agent-skills-build-verification-2026-10-22.md) records **165/165 portable skills passing `skills-ref` 0.1.0** and all 165 included by its prompt generator, pinned to upstream commit `69ef37e9424c0a7ea9dd2293b559e43ec8176379`. This is point-in-time compatibility with the [official specification](https://agentskills.io/specification), not foundation certification, a specification version called “1.0” or “v2”, or proof of model adherence or learner outcomes. No hosted update is implied by these local checks.

For developers: [format, export and version details](docs/AGENT_SKILLS.md). For educators and contributors: [quality criteria and limits](docs/SKILL_QUALITY.md).

---

## Architecture

This repository implements the skill library and MCP adapter. The Context Engine (Layer 2) and Orchestrator (Layer 3) are architectural proposals, not implemented services here. For the design, see [ARCHITECTURE.md](docs/ARCHITECTURE.md).

### For developers: the YAML schema

Every skill opens with a machine-readable YAML header including skill ID, domain, evidence strength, evidence sources, typed input/output schemas, chaining metadata, and tags. See any skill file under `skills/` for the full format, or [ARCHITECTURE.md](docs/ARCHITECTURE.md) for the schema reference.

### MCP Server

The MCP source supports local stdio and self-hosted Streamable HTTP. The library-operated public endpoint is retiring with v3.1.0; no public access signup is offered. See [migration options](docs/HOSTED_MCP_ACCESS.md).

For local MCP, build from the source checkout and configure your client to launch it over stdio. No Vercel, access token or email-provider configuration is required. Clients restricted to remote connectors need an endpoint they operate and configure with their own origin and authentication. [Setup instructions](mcp-server/README.md) cover both routes.

The server exposes:
- **157 tools** (153 model-invocable skills + 4 discovery tools: `list_skills`, `find_skills`, `suggest_skills`, `get_skill_details`)
- **165 prompts** (all skills, including the 12 marked `disable-model-invocation: true`, remain available for explicit prompt use)

Source code, local setup, and development instructions: [`mcp-server/`](mcp-server/)

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for inclusion criteria. The standard is high intentionally — every skill must be grounded in named evidence, honestly rated, and practically useful. The library's value depends on its rigour.

### Workflow for adding or revising a skill

Edit the canonical skill and its resources, then regenerate `registry.json`, `mcp-server/src/skills.json`, and the multi-platform plugin bundles (`python3 scripts/build-plugins.py`). Generate and validate the portable edition separately; generated `dist/` folders stay ignored. The [contributor guide](CONTRIBUTING.md#validation-before-a-pull-request) gives dependency setup, exact checks and files to include. Updating a clone does not necessarily refresh an installed plugin cache or copied skill; follow the client update instructions. A rebuilt local MCP snapshot is not a hosted release.

---

## Credit

Built by [Gareth Manning](https://substack.com/@garethmanning) — educator, curriculum designer, and learning systems designer. 20 years of international education experience across 27 countries.

## Licence

The educational skills, documentation, examples, and curriculum materials in this repository are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Open. Forkable. Share alike. See the [LICENSE](LICENSE) file for the repository-level notice and full legal terms.
