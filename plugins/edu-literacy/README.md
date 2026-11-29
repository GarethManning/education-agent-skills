# Literacy, EAL & Classroom Discourse

17 evidence-based skills for disciplinary reading and writing, critical media evaluation, EAL/D vocabulary and sentence frames, hinge questions, Socratic seminars, and dialogic classroom talk.

- **Plugin ID:** `edu-literacy` (v3.2.0)
- **Included Skills:** 17 skills across 3 domain(s)
- **Best For:** Teachers in any subject (including STEM, humanities, and EAL/D) strengthening classroom questioning, hinge checks, academic vocabulary, and disciplinary writing.
- **Licence:** CC-BY-SA-4.0

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-literacy`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-literacy` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-literacy --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-literacy
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-literacy`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-literacy@education-agent-skills
```

## Try These Starter Prompts

- *"Pull out the tricky academic vocabulary in this [science / history] text for my EAL learners and write tiered sentence frames for class discussion."*
- *"Create a writing scaffold to help [Grade 9] students structure an evidence-based [lab report / argument essay] without writing it for them."*
- *"Write a mid-lesson hinge question and a 15-minute Socratic discussion sequence to surface misconceptions about [climate feedback loops / theme in Macbeth]."*

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Academic Language Sentence Frame Generator** (`academic-language-sentence-frame-generator`) | Strong | Generate tiered sentence frames for academic tasks that scaffold language production across proficiency levels. Use when EAL students need structured language support for classroom discourse. |
| **Argument Structure Scaffold Generator** (`argument-structure-scaffold-generator`) | Strong | Generate argument structure scaffolds using Toulmin, PEEL, or CER frameworks for a specific claim or question. Use when teaching argumentative or analytical writing across any subject. |
| **Critical Thinking Task Designer** (`critical-thinking-task-designer`) | Strong | Design a critical thinking task targeting specific skills like evaluating evidence, identifying bias, or analysing arguments. Use when embedding critical analysis into subject lessons. |
| **Dialogic Teaching Move Generator** (`dialogic-teaching-move-generator`) | Strong | Generate follow-up teaching moves that extend student thinking after a specific classroom response. Use when a student says something worth exploring and the teacher wants to deepen the dialogue. |
| **Disciplinary Writing Scaffold** (`disciplinary-writing-scaffold`) | Strong | Create a writing scaffold teaching the genre conventions specific to an academic discipline. Use when students write lab reports, historical essays, or other discipline-specific text types. |
| **Discussion Protocol Selector & Facilitation Guide** (`discussion-protocol-selector`) | Strong | Select and configure a structured discussion protocol matched to the purpose, topic, and group readiness. Use when planning classroom discussions, Socratic seminars, or structured debate. |
| **Hinge Question Designer** (`hinge-question-designer`) | Strong | Design a diagnostic hinge question that reveals whether students understand enough to move on. Use when planning key checkpoints mid-lesson during explicit or direct instruction. |
| **Language Demand Analyser** (`language-demand-analyser`) | Strong | Analyse the language demands of a classroom task to identify barriers for EAL and multilingual learners. Use when adapting tasks, planning support, or assessing linguistic accessibility. |
| **Media Literacy Deconstruction Protocol** (`media-literacy-deconstruction-protocol`) | Moderate | Design a media deconstruction protocol analysing persuasion, bias, or representation in media texts. Use when teaching students to critically read advertisements, news, or social media content. |
| **Perspective-Taking Designer** (`perspective-taking-designer`) | Moderate | Design structured perspective-taking activities with anti-projection guardrails. Develops genuine understanding of complexity across history, social sciences, and literature — not performed empathy. |
| **Reading Comprehension Strategy Selector** (`reading-comprehension-strategy-selector`) | Strong | Select and sequence reading comprehension strategies matched to a specific text's challenges and demands. Use when students struggle with a text or need targeted reading support. |
| **Scaffolded Task Modifier** (`scaffolded-task-modifier`) | Strong | Modify a classroom task with language scaffolds that preserve cognitive demand for EAL learners. Use when adapting existing tasks for students at different English proficiency levels. |
| **Sheltered Instruction Lesson Modifier** (`sheltered-instruction-lesson-modifier`) | Strong | Modify a lesson plan using SIOP sheltered instruction principles to support language learners across all four skills. Use when planning lessons for classes that include EAL students. |
| **Socratic Questioning Sequence Generator** (`socratic-questioning-sequence-generator`) | Strong | Generate a Socratic questioning sequence that develops conceptual understanding through guided inquiry. Use when facilitating philosophical discussions, concept exploration, or critical examination. |
| **Source Credibility Evaluation Protocol** (`source-credibility-evaluation-protocol`) | Strong | Design a source evaluation protocol using lateral reading and credibility checks for digital information. Use when students need to evaluate websites, online sources, or social media claims. |
| **Text Complexity Analyser & Scaffold Designer** (`text-complexity-analyser`) | Strong | Analyse text complexity across quantitative, qualitative, and reader-task dimensions with scaffolding recommendations. Use when selecting texts, assessing readability, or planning reading support. |
| **Vocabulary Tiering Tool** (`vocabulary-tiering-tool`) | Strong | Tier vocabulary from a text or topic into everyday, academic, and technical categories with teaching priorities. Use when pre-teaching vocabulary or identifying language barriers in a text. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-literacy/`; edit canonical sources and run `python3 scripts/build-plugins.py`.

</details>
