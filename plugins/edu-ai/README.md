# AI Literacy & AI Learning Design

21 evidence-based skills bridging classroom AI literacy (assignment boundaries, output audits, hallucination checks) and AI learning science (adaptive hints, digital worked examples, feedback design, tutoring dialogues).

- **Plugin ID:** `edu-ai` (v3.2.0)
- **Included Skills:** 21 skills across 2 domain(s)
- **Best For:** Teachers redesigning AI-era assignments, university faculty, and EdTech / AI learning engineers.
- **Licence:** CC-BY-SA-4.0

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-ai`** (leave `edu-student` off in teacher workspaces).
3. Alternatively, download `edu-ai` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-ai --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-ai
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-ai`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-ai@education-agent-skills
```

## Try These Starter Prompts

- *"Review my [Year 11 essay / university case study] — map where AI helps vs. undermines learning and draft a clear student AI policy."*
- *"Design a class activity where [Grade 10] students audit an AI-generated answer on [genetics / climate policy] to spot hallucinations and weak evidence."*
- *"Build a digital worked-example sequence with fading scaffolds and graduated hints for [balancing equations / Python loops] so learners avoid over-reliance."*

## On-Demand (Explicit-Only) Skills

These specialised workflows do **not** trigger automatically during everyday chats so they never derail routine planning. Ask for them explicitly by name — or invoke `/edu-ai:<skill>` in Claude Code or `$<skill>` in Codex:

- **Cognitive Tutoring Architecture Designer** (`cognitive-tutoring-architecture-designer`)
- **Individual Spacing Algorithm Explainer** (`individual-spacing-algorithm-explainer`)

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **Adaptive Hint Sequence Designer** (`adaptive-hint-sequence-designer`) | Strong | Generate a cascading hint sequence for a problem type, revealing progressively without giving answers. Use when designing tutoring dialogues or scaffolded worksheets. |
| **AI Expertise Interrogation Designer** (`ai-expertise-interrogation-designer`) | Moderate | Design a Funhouse Mirror activity where students use their own domain expertise to detect AI distortions, omissions, and overconfidence. Use when students know a subject well enough to evaluate AI claims about it. |
| **AI-Facilitated Collaborative Learning Designer** (`ai-facilitated-collaborative-learning-designer`) | Moderate | Design AI-supported collaborative tasks that structure group interaction and address participation problems. Use when students struggle to collaborate effectively on group tasks. |
| **AI Feedback Design Principles** (`ai-feedback-design-principles`) | Strong | Audit and redesign AI-generated feedback for pedagogical quality, timing, and learning impact. Use when building or reviewing automated feedback in digital learning tools. |
| **AI Hallucination Fact-Check Protocol** (`ai-hallucination-fact-check-protocol`) | Moderate | Design a fact-checking protocol for AI-generated text, extending SIFT with AI-specific adaptations for hallucination detection. Use when students need to verify AI claims and citations. |
| **AI Learning Boundary Mapper** (`ai-learning-boundary-mapper`) | Moderate | Map which elements of an assignment benefit from AI assistance vs. which AI use undermines. Use when redesigning tasks for AI-age classrooms or setting defensible AI use policies for specific assignments. |
| **AI Output Critical Audit Designer** (`ai-output-critical-audit-designer`) | Strong | Design a structured protocol for auditing AI-generated text against Ennis's six CT standards. Use when students need to critically evaluate AI output in any subject. |
| **AI Socratic Dialogue Designer** (`ai-socratic-dialogue-designer`) | Moderate | Design a multi-round questioning sequence for interrogating AI chatbot answers, tracking how responses shift and distinguishing genuine updates from sycophantic capitulation. Use when teaching students to probe AI critically. |
| **Cognitive Tutoring Architecture Designer** (`cognitive-tutoring-architecture-designer`) | Strong | Map knowledge components and skill hierarchies for a cognitive tutoring system or adaptive learning platform. Use when designing intelligent tutoring software or skill-based mastery systems. |
| **Digital Worked Example Sequence** (`digital-worked-example-sequence`) | Strong | Create an interactive digital worked example sequence with fading for online or blended delivery. Use when building e-learning modules, LMS content, or app-based instruction. |
| **Disciplinary AI Literacy Sequence Designer** (`disciplinary-ai-literacy-sequence-designer`) | Moderate | Design a sequence where students compare AI's handling of the same question across disciplines, developing a mental model of where AI is reliable vs. distorting based on knowledge type. |
| **Erroneous Example Designer** (`erroneous-example-designer`) | Moderate | Design deliberately flawed examples that develop error-detection skills and deepen understanding. Use when students make characteristic errors and need practice spotting mistakes. |
| **Formative Assessment Loop Designer for AI Systems** (`formative-assessment-loop-designer`) | Strong | Design an adaptive assessment loop where each student response triggers the next instructional move. Use when building technology-enhanced formative assessment cycles. |
| **Individual Spacing Algorithm Explainer** (`individual-spacing-algorithm-explainer`) | Strong | Explain and configure individual spacing algorithms using student performance data and forgetting curves. Use when personalising retention schedules in adaptive learning platforms. |
| **Intelligent Tutoring Dialogue Designer** (`intelligent-tutoring-dialogue-designer`) | Strong | Script a multi-turn tutoring dialogue with branching responses for anticipated student difficulties. Use when designing AI tutors, chatbot interactions, or structured one-to-one support scripts. |
| **Learning Analytics Interpretation Guide** (`learning-analytics-interpretation-guide`) | Moderate | Interpret learning analytics data and translate dashboard findings into actionable teaching decisions. Use when reviewing LMS data, quiz patterns, or engagement metrics. |
| **Metacognitive Monitoring in AI Contexts** (`metacognitive-monitoring-ai-contexts`) | Moderate | Design metacognitive checkpoints that prevent AI-assisted learning from bypassing genuine understanding. Use when students use AI tools and may overestimate their own comprehension. |
| **Productive Failure & Desirable Difficulty Designer** (`productive-failure-desirable-difficulty-designer`) | Strong | Redesign a direct instruction sequence to include productive struggle before the explanation phase. Use when teaching concepts that benefit from failure-first approaches. |
| **Prompt Literacy Sequence Designer** (`prompt-literacy-sequence-designer`) | Low Moderate | Design a learning sequence teaching prompt quality — comparing vague vs. refined prompts to show why specificity and context transform AI output. Use when students use AI without understanding why output quality varies. |
| **Self-Explanation Prompt Designer** (`self-explanation-prompt-designer`) | Strong | Create self-explanation prompts that deepen understanding of worked examples, texts, or diagrams. Use when students read material passively without engaging with underlying principles. |
| **Worked Example to Problem Solving Transition Designer** (`worked-example-to-problem-solving-transition-designer`) | Strong | Design the transition from worked examples to independent problem-solving using expertise-reversal principles. Use when students follow examples but cannot solve problems alone. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-ai/`; edit canonical sources and run `python3 scripts/build-plugins.py`.
3 long skill guide(s) have worked examples, evidence essays, or extended prompt templates placed verbatim in `references/` to fit Antigravity's 24,000-byte inline limit with zero content loss.

</details>
