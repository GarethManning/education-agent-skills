# Historical Thinking & Primary Sources

10 specialized skills grounded in historical thinking research: evaluating central historical questions, curating and adapting primary sources, modelling sourcing/corroboration/contextualisation, and building document-based lessons.

- **Plugin ID:** `edu-history` (v3.2.0)
- **Included Skills:** 10 skills across 1 domain(s)
- **Best For:** History, social studies, and humanities teachers (kept separate so STEM teachers stay uncluttered).
- **Licence:** CC-BY-SA-4.0

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-history`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-history` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-history --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-history
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-history`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-history@education-agent-skills
```

## Try These Starter Prompts

- *"Turn [the causes of WWI / the Industrial Revolution] into a primary-source inquiry lesson with a testable central question for [Year 10]."*
- *"Adapt this 19th-century primary source excerpt for [Grade 7] readers while preserving its historical bias and analytical tension."*
- *"Design a short historical thinking assessment that tests corroboration and sourcing rather than memorised dates."*

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Central Historical Question Evaluator** (`central-historical-question-evaluator`) | Strong | Evaluate a teacher-drafted central historical question for its capacity to drive genuine historical inquiry. Use when assessing whether a question will generate real evidence-weighing or produce shallow responses. |
| **Close Reading Skill Builder** (`close-reading-skill-builder`) | Strong | Build students' capacity to read historical documents closely — attending to word choice, tone, and rhetoric as evidence of perspective. Use when students summarise sources without analysing language. |
| **Contextualisation Skill Builder** (`contextualisation-skill-builder`) | Moderate | Build students' capacity to place historical documents in their temporal and social context. Use when students read sources without considering what was happening at the time, or know the context but don't deploy it. |
| **Corroboration Skill Builder** (`corroboration-skill-builder`) | Moderate | Build students' capacity to compare accounts across multiple historical sources — identifying agreements, contradictions, and gaps. Use when students treat individual documents as complete answers rather than partial perspectives. |
| **Document-Based Lesson Designer** (`document-based-lesson-designer`) | Strong | Design a complete document-based history lesson using the Reading Like a Historian four-part structure. Use when planning a primary source inquiry lesson or converting a textbook lesson into document-based investigation. |
| **Historical Document Set Curator** (`historical-document-set-curator`) | Moderate | Design a document set for a document-based lesson — selecting and sequencing sources for analytical tension around a central question. Use when assembling sources for a new lesson or when an existing set produces flat responses. |
| **Historical Source Adapter** (`historical-source-adapter`) | Moderate | Adapt a historical primary source for classroom use — modifying complexity and length while preserving features for sourcing, close reading, and corroboration. Use when a primary source is too complex for the target age group. |
| **Historical Thinking Assessment Designer** (`historical-thinking-assessment-designer`) | Strong | Design formative assessments that make students' historical thinking visible — revealing whether they source, close-read, contextualise, and corroborate. Use when assessing historical thinking skills or planning a diagnostic. |
| **Historical Thinking Strategy Modelling Guide** (`historical-thinking-strategy-modelling-guide`) | Strong | Design a teacher think-aloud that models historical thinking strategies with a specific document. Use when planning explicit strategy instruction or when students follow a protocol without understanding the underlying reasoning. |
| **Sourcing Skill Builder** (`sourcing-skill-builder`) | Strong | Build students' capacity to interrogate a historical source before reading — asking who authored it, when, why, and what this means for reliability. Use when students read documents without attending to authorship. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-history/`; edit canonical sources and run `python3 scripts/build-plugins.py`.
4 long skill guide(s) have worked examples, evidence essays, or extended prompt templates placed verbatim in `references/` to fit Antigravity's 24,000-byte inline limit with zero content loss.

</details>
