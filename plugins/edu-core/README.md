# Classroom Teaching & Assessment

Start-here pack for classroom teachers and university lecturers: 26 Strong/Moderate evidence-based skills covering backwards design, rubrics, assessment validity, explicit instruction, cognitive load, spacing, and retrieval practice.

- **Plugin ID:** `edu-core` (v3.2.0)
- **Included Skills:** 26 skills across 3 domain(s)
- **Best For:** K-12 teachers, university lecturers, and instructional designers (Day-1 starting plugin).
- **Licence:** CC-BY-SA-4.0

> **Choosing Between Curriculum & Assessment Packs:** Everyday unit plans, marking rubrics, and validity checks → **`edu-core`**; statutory coverage audits, crosswalks, PD, and coaching → **`edu-leadership`**; Manning competency bands, single-point/5-level rubrics, and pathway menus → **`edu-systems`** (opt-in).

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-core`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-core` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-core --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-core
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-core`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-core@education-agent-skills
```

## Try These Starter Prompts

- *"Plan a 6-week unit on [cells / fractions / the Cold War] for [Year 9], with a spaced retrieval schedule and quick quiz starters."*
- *"Build a clear assessment rubric for [a persuasive essay / science lab report] for [Year 7], and check that it actually measures my learning goal."*
- *"Design a 45-minute lesson introducing [linear equations / photosynthesis] with teacher modelling, guided practice, and checks for understanding."*

## Included Custom Agent

- **`unit-architect`** — Practical classroom unit and lesson co-planner that sequences backwards design, cognitive load, spacing, retrieval, and assessment validity skills from edu-core into ready-to-teach drafts. *(Select in Antigravity's agent picker or invoke in Claude Code.)*

## On-Demand (Explicit-Only) Skills

These specialised workflows do **not** trigger automatically during everyday chats so they never derail routine planning. Ask for them explicitly by name — or invoke `/edu-core:<skill>` in Claude Code or `$<skill>` in Codex:

- **Formative Assessment Technique Selector** (`formative-assessment-technique-selector`)

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Assessment Validity Checker** (`assessment-validity-checker`) | Strong | Audit a proposed assessment for construct validity, reliability, and alignment to learning objectives. Use when reviewing or quality-assuring assessments before deployment. |
| **Backwards Design Unit Planner** (`backwards-design-unit-planner`) | Strong | Plan a unit using backwards design from desired outcomes through assessment evidence to learning activities. Use when starting a new unit or redesigning an existing one from standards. |
| **Checking for Understanding Protocol Designer** (`checking-for-understanding-protocol-designer`) | Strong | Design a checking-for-understanding protocol with specific techniques for each lesson stage. Use when planning systematic comprehension checks during explicit or direct instruction. |
| **Cognitive Load Analyser** (`cognitive-load-analyser`) | Strong | Analyse a learning task for cognitive load problems and recommend specific design improvements. Use when tasks overwhelm students, instructions feel complex, or materials need simplifying. |
| **Competency Unpacker** (`competency-unpacker`) | Strong | Unpack a broad standard or competency descriptor into specific, assessable success criteria and sub-skills. Use when interpreting curriculum standards or writing learning objectives. |
| **Criterion-Referenced Rubric Generator** (`criterion-referenced-rubric-generator`) | Strong | Generate a criterion-referenced rubric with descriptive performance levels for a task or objective. Use for marking guides and general curriculum contexts. For Manning programmes where Competent = success, use coherent-rubric-logic-builder instead. |
| **Curriculum Knowledge Architecture Designer** (`curriculum-knowledge-architecture-designer`) | Moderate | Map the epistemic structure of a subject to determine knowledge types and inform curriculum sequencing. Use when designing courses, restructuring programmes, or analysing knowledge architecture. |
| **Differentiation Adapter** (`differentiation-adapter`) | Moderate | Adapt a classroom task for specific learner needs while preserving the core learning objective intact. Use when differentiating for SEND, EAL, gifted, ADHD, dyslexia, or anxiety. |
| **Discipline-Specific Critical Thinking Task Designer** (`discipline-specific-critical-thinking-task-designer`) | Strong | Design discipline-specific critical thinking tasks grounded in knowledge-contingent reasoning rather than generic skills. Use when embedding higher-order thinking into subject content. |
| **Dual Coding Designer** (`dual-coding-designer`) | Strong | Design a visual complement to verbal content using dual coding principles for stronger encoding. Use when creating slides, diagrams, posters, or visual explanations of complex concepts. |
| **Elaborative Interrogation Prompt Generator** (`elaborative-interrogation-generator`) | Strong | Generate elaborative interrogation prompts that deepen encoding through targeted why and how questions. Use when students memorise without understanding or need deeper processing of content. |
| **Explicit Instruction Sequence Builder (I Do / We Do / You Do)** (`explicit-instruction-sequence-builder`) | Strong | Build a complete explicit instruction sequence from teacher modelling through guided practice to independent work. Use when teaching new skills, procedures, or concepts through direct instruction. |
| **Feedback Quality Analyser & Rewriter** (`feedback-quality-analyser`) | Strong | Analyse existing written feedback for quality, specificity, actionability, and impact on student learning. Use when reviewing teacher or peer feedback to improve feedback practices. |
| **Formative Assessment Technique Selector** (`formative-assessment-technique-selector`) | Strong | Select the right formative assessment technique for a specific learning moment, purpose, and age group. Use when choosing how to check understanding during, between, or after lessons. |
| **Gap Analysis from Student Work** (`gap-analysis-from-student-work`) | Strong | Analyse student work against criteria to identify specific gaps between current performance and learning objectives. Use when reviewing submissions, planning feedback, or diagnosing learning needs. |
| **Interleaving Unit Planner** (`interleaving-unit-planner`) | Strong | Redesign a blocked topic sequence into an interleaved plan with mixed practice across related topics. Use when planning units, homework schedules, or revision programmes. |
| **KUD Knowledge Type Mapper** (`kud-knowledge-type-mapper`) | Moderate | Classify curriculum content into Know, Understand, and Do categories to align teaching and assessment approaches. Use when planning units, writing objectives, or selecting assessment methods. |
| **Learning Progression Builder** (`learning-progression-builder`) | Moderate | Build a learning progression showing prerequisite-to-mastery steps for a target skill or understanding. Use when sequencing content, designing diagnostics, or mapping prerequisite gaps. |
| **Lesson Opening Designer** (`lesson-opening-designer`) | Strong | Design a lesson opening that activates prior knowledge and connects previous learning to today's content. Use when planning lesson starters, retrieval openers, or advance organisers. |
| **Practice Problem Sequence Designer** (`practice-problem-sequence-designer`) | Strong | Generate a scaffolded sequence of practice problems with graduated difficulty and strategic variability. Use when creating worksheets, homework sets, or independent practice materials. |
| **Project Brief Designer (PBL)** (`project-brief-designer`) | Moderate | Design a project-based learning brief with a driving question, milestones, and assessment criteria. Use when planning PBL units, inquiry projects, or extended investigations. |
| **Retrieval Practice Question Generator** (`retrieval-practice-generator`) | Strong | Generate retrieval practice questions at varied difficulty levels for a topic or concept. Use when creating quiz starters, revision activities, or low-stakes testing materials. |
| **Scope and Sequence Designer** (`scope-and-sequence-designer`) | Moderate | Design a scope and sequence showing vertical and horizontal curriculum coherence across a programme or year. Use when building new programmes, restructuring subjects, or ensuring progression. |
| **Spaced Practice Schedule Builder** (`spaced-practice-scheduler`) | Strong | Design a spaced retrieval schedule for any topic list and timeline. Use when planning units, term sequences, or revision programmes. |
| **Think-Aloud Script Generator** (`think-aloud-script-generator`) | Strong | Script a teacher think-aloud demonstrating expert reasoning processes for a specific task. Use when modelling problem-solving, writing, reading comprehension, or analytical processes. |
| **Worked Example Designer with Completion Fading** (`worked-example-fading-designer`) | Strong | Design a worked example fading sequence from fully worked examples through to independent practice. Use when teaching procedures, algorithms, or multi-step processes to novice learners. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-core/`; edit canonical sources and run `python3 scripts/build-plugins.py`.
3 long skill guide(s) have worked examples, evidence essays, or extended prompt templates placed verbatim in `references/` to fit Antigravity's 24,000-byte inline limit with zero content loss.

</details>
