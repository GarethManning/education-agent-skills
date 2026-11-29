# Inclusion, Wellbeing & Self-Regulation

20 evidence-based skills for Universal Design for Learning (UDL), classroom belonging, motivation diagnostics, restorative and trauma-informed routines, and metacognitive self-regulation scaffolds.

- **Plugin ID:** `edu-inclusion` (v3.2.0)
- **Included Skills:** 20 skills across 3 domain(s)
- **Best For:** Classroom teachers, SENCO/inclusion leads, pastoral teams, and advisory educators.
- **Licence:** CC-BY-SA-4.0

> **Non-Clinical & Safeguarding Boundary:** These skills support inclusive classroom design, belonging, and trauma-informed routines — they are **not** clinical tools. They never diagnose ADHD, dyslexia, autism, or trauma, and never replace IEPs, legal accommodations, or specialist/safeguarding referrals.

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-inclusion`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-inclusion` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-inclusion --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-inclusion
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-inclusion`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-inclusion@education-agent-skills
```

## Try These Starter Prompts

- *"Audit my lesson plan for hidden access barriers and recommend the single highest-impact UDL change without lowering expectations."*
- *"My [Year 8] students are disengaged and giving up quickly on [independent tasks] — diagnose what is blocking motivation and redesign the task."*
- *"Build a short goal-setting, self-monitoring, and error-analysis routine so my [Grade 10] class learns to plan and check their own work."*

## Included Custom Agent

- **`inclusion-access-partner`** — Universal-first inclusive design partner helping educators remove access barriers, strengthen belonging and motivation, and scaffold self-regulated learning without lowering expectations or crossing clinical boundaries. *(Select in Antigravity's agent picker or invoke in Claude Code.)*

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Agency Scaffold Generator** (`agency-scaffold-generator`) | Moderate | Generate scaffolds that gradually increase student choice, voice, and ownership within a learning task. Use when students depend heavily on teacher direction and need to develop autonomy. |
| **Awe & Wonder Experience Designer** (`awe-wonder-experience-designer`) | Emerging | Design a moment of awe or wonder that hooks curiosity and deepens emotional engagement with content. Use when opening units, introducing surprising material, or reigniting student interest. |
| **Belonging & Classroom Culture Designer** (`belonging-classroom-culture-designer`) | Strong | Design targeted interventions that strengthen belonging and inclusion for specific classroom dynamics. Use when students feel isolated, cliques form, or new students need integrating. |
| **Error Analysis Protocol** (`error-analysis-protocol`) | Moderate | Design an error analysis protocol to diagnose the root cause of student mistakes and misconceptions. Use when error patterns appear in student work and targeted feedback is needed. |
| **Flow State Condition Designer** (`flow-state-condition-designer`) | Moderate | Optimise a learning activity for flow by balancing challenge level, skill, clear goals, and immediate feedback. Use when students are bored, anxious, or disengaged during a task. |
| **Goal-Setting Protocol Designer** (`goal-setting-protocol-designer`) | Strong | Design a structured goal-setting protocol using SMART or implementation-intention frameworks for students. Use when launching units, projects, or developing student self-direction habits. |
| **Implementation Intention Designer** (`implementation-intention-designer`) | Strong | Create if-then implementation intentions and WOOP plans for specific student behaviour change goals. Use when students know what to do but struggle to follow through on habits or routines. |
| **Metacognitive Prompt Library** (`metacognitive-prompt-library`) | Strong | Build a library of metacognitive prompts targeting planning, monitoring, or evaluation for a specific task. Use when developing students' thinking-about-thinking during independent work. |
| **Motivation Diagnostic & Task Redesign** (`motivation-diagnostic-task-redesign`) | Strong | Diagnose motivation problems in a task using self-determination theory and redesign for autonomy, competence, and relatedness. Use when students are disengaged, resistant, or going through the motions. |
| **PERMA-Based Lesson Designer** (`perma-based-lesson-designer`) | Moderate | Design a lesson that embeds PERMA wellbeing elements alongside academic learning objectives. Use when planning lessons that intentionally support both content mastery and student flourishing. |
| **Restorative Practice Protocol Designer** (`restorative-practice-protocol-designer`) | Moderate | Design a restorative practice protocol for addressing harm, rebuilding trust, and restoring relationships. Use when managing conflict, behavioural incidents, or relationship breakdown between students. |
| **RULER Emotional Literacy Sequence** (`ruler-emotional-literacy-sequence`) | Strong | Design a RULER emotional literacy sequence for recognising, understanding, labelling, expressing, and regulating emotions. Use when students struggle with emotional regulation, conflict, or anxiety. |
| **Self-Efficacy Builder Sequence** (`self-efficacy-builder-sequence`) | Strong | Design a mastery experience sequence that systematically builds student confidence in a skill they avoid. Use when students say 'I can't do this', avoid tasks, or show learned helplessness. |
| **Self-Regulation Scaffold Generator** (`self-regulation-scaffold-generator`) | Strong | Generate scaffolds supporting student self-regulation across planning, monitoring, and evaluation phases. Use when students struggle to manage their own learning during extended or independent tasks. |
| **Study Strategy Selector & Guide** (`study-strategy-selector`) | Strong | Select evidence-based study strategies matched to material type, learning goal, and student habits. Use when advising students on revision techniques, homework, or independent study approaches. |
| **Trauma-Informed Practice Designer** (`trauma-informed-practice-designer`) | Moderate | Design trauma-informed classroom practices that prioritise safety, predictability, connection, and regulation. Use when student behaviour may be trauma-related or the class needs a sensitive approach. |
| **UDL Barrier Anticipator** (`udl-barrier-anticipator`) | Moderate | Predicts access barriers in a learning task before delivery, given a learner variability profile. Distinguishes between barriers addressable through design and those requiring specialist support. |
| **UDL Lesson Auditor** (`udl-lesson-auditor`) | Moderate | Audits an existing lesson against UDL's three principles — engagement, representation, and action/expression. Identifies specific access barriers and suggests concrete modifications ranked by impact. |
| **UDL Options Designer** (`udl-options-designer`) | Moderate | Generates multiple means of engagement, representation, and action/expression for a given learning goal. Produces specific, practical alternatives — not generic options — and recommends the highest-impact single change. |
| **Wellbeing-Learning Connection Mapper** (`wellbeing-learning-connection-mapper`) | Moderate | Map evidence-based connections between a wellbeing initiative and specific academic learning outcomes. Use when justifying wellbeing programmes, integrating SEL, or linking pastoral and academic work. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-inclusion/`; edit canonical sources and run `python3 scripts/build-plugins.py`.

</details>
