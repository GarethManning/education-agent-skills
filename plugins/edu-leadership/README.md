# Leadership, PD & Curriculum Alignment

14 evidence-based skills for curriculum leads, coaches, and school leaders: active PD workshops, non-judgemental observation look-fors, Lesson Study, statutory coverage audits, framework crosswalks, KUD authoring, and a wellbeing/SEL-calibrated 7-role panel review.

- **Plugin ID:** `edu-leadership` (v3.2.0)
- **Included Skills:** 14 skills across 2 domain(s)
- **Best For:** Heads of Department, curriculum directors, instructional coaches, and school leaders.
- **Licence:** CC-BY-SA-4.0

> **Choosing Between Curriculum & Assessment Packs:** Everyday unit plans, marking rubrics, and validity checks → **`edu-core`**; statutory coverage audits, crosswalks, PD, and coaching → **`edu-leadership`**; Manning competency bands, single-point/5-level rubrics, and pathway menus → **`edu-systems`** (opt-in).

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-leadership`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-leadership` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-leadership --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-leadership
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-leadership`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-leadership@education-agent-skills
```

## Try These Starter Prompts

- *"Design a 90-minute active staff workshop on [retrieval practice / formative questioning] that avoids passive slides and gets teachers practising real moves."*
- *"Build a non-judgemental peer observation protocol with clear look-fors and a coaching conversation guide focused on [checking for understanding]."*
- *"Compare our school curriculum framework against [national statutory standards] to produce a coverage audit and flag genuine gaps."*

## Included Custom Agent

- **`curriculum-panel-reviewer`** — Structured curriculum quality assurance and professional-learning partner for statutory coverage audits, framework crosswalks, KUD authoring, and isolated wellbeing/SEL-calibrated panel reviews in edu-leadership. *(Select in Antigravity's agent picker or invoke in Claude Code.)*

## On-Demand (Explicit-Only) Skills

These specialised workflows do **not** trigger automatically during everyday chats so they never derail routine planning. Ask for them explicitly by name — or invoke `/edu-leadership:<skill>` in Claude Code or `$<skill>` in Codex:

- **Panel review — seven-role independent-mode review of framework artefacts** (`panel-review`) *(currently calibrated for wellbeing/SEL — adapt roles for other subjects)*

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Competency Framework Translator** (`competency-framework-translator`) | Moderate | Translate an external competency framework like DigComp, GreenComp, or ISTE into classroom-ready activities. Use when implementing framework standards in specific teaching contexts. |
| **Coverage Audit** (`coverage-audit`) | Moderate | Takes a curriculum framework and a statutory or accreditation requirement list; produces a coverage table, gap summary, and CSV showing which framework content covers each requirement and where gaps exist. |
| **Curriculum Crosswalk** (`curriculum-crosswalk`) | Moderate | Compares two or more band-tagged frameworks and produces a framework-neutral topic matrix showing coverage and gaps across all inputs, plus an optional reference-centric PLC crosswalk document when a reference framework is supplied. |
| **Developmental Band Translator** (`developmental-band-translator`) | Moderate | Tags harness-decomposed curriculum items (KUDs, LTs, criteria) with a school's developmental band metadata while preserving source voice and labels. Supply the band schema; the skill derives mapping rules from it. |
| **Instructional Coaching Conversation Guide** (`instructional-coaching-conversation-guide`) | Moderate | Generate a coaching conversation guide with questions, protocols, and follow-up actions for a teaching focus. Use when preparing for coaching sessions, mentoring, or peer feedback conversations. |
| **KUD Chart Author** (`kud-chart-author`) | Moderate | Authors or reviews Know/Understand/Do charts for competency-based learning targets across developmental bands. Handles seven input types from raw curriculum documents to existing LT sets. Routes to upstream skills when stronger inputs are available. |
| **Lesson Observation Protocol Designer** (`lesson-observation-protocol-designer`) | Moderate | Design a focused lesson observation protocol with specific look-fors and evidence collection methods. Use when planning peer observations, coaching visits, or developmental classroom visits. |
| **Lesson Study Cycle Designer** (`lesson-study-cycle-designer`) | Strong | Design a complete lesson study cycle from research question through collaborative planning to research lesson. Use when planning jugyou kenkyuu or collaborative teacher inquiry into practice. |
| **Panel review — seven-role independent-mode review of framework artefacts** (`panel-review`) | Medium | Seven-role curriculum artefact review calibrated for wellbeing/SEL. Uses simulated perspectives in one session; mean>=88 and no role<70 are practitioner heuristics, not validated gates. |
| **Pedagogical Content Knowledge Developer** (`pedagogical-content-knowledge-developer`) | Strong | Develop pedagogical content knowledge for a topic by surfacing common misconceptions and effective representations. Use when preparing to teach unfamiliar content or improving teaching of hard topics. |
| **Professional Development Session Designer** (`professional-development-session-designer`) | Strong | Design a professional development session using adult learning principles with active teacher engagement. Use when planning INSET days, CPD workshops, or staff training sessions. |
| **Reflective Practice Prompt Generator** (`reflective-practice-prompt-generator`) | Moderate | Generate structured reflection prompts for a specific teaching experience or professional learning challenge. Use when debriefing lessons, journaling, or preparing for coaching conversations. |
| **Teacher Inquiry Cycle Designer** (`teacher-inquiry-cycle-designer`) | Strong | Design a practitioner inquiry cycle from research question through data collection to evidence-informed action. Use when starting action research, teacher-led investigation, or professional inquiry. |
| **Technological Pedagogical Content Knowledge Developer** (`technological-pedagogical-content-knowledge-developer`) | Moderate | Develop TPACK for integrating a specific technology or AI tool into subject teaching with pedagogical alignment. Use when adopting new ed-tech, reviewing AI tools, or planning technology integration. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-leadership/`; edit canonical sources and run `python3 scripts/build-plugins.py`.
2 long skill guide(s) have worked examples, evidence essays, or extended prompt templates placed verbatim in `references/` to fit Antigravity's 24,000-byte inline limit with zero content loss.

</details>
