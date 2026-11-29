# Student Study Coach (Learner Mode)

Standalone learner-facing study partner (13 Domain-20 skills). Protects desirable difficulty with retrieve-first gates, explain-first checks, graduated hints, confidence calibration, and unassisted readiness checks. Install ONLY in a separate learner workspace.

- **Plugin ID:** `edu-student` (v3.2.0)
- **Included Skills:** 13 skills across 1 domain(s)
- **Best For:** Learners (secondary, undergrad, self-directed) and teachers testing study mode in an isolated sandbox workspace.
- **Licence:** CC-BY-SA-4.0

> **IMPORTANT — Standalone Learner Mode Only:** Install `edu-student` alone in a dedicated learner workspace or project. Do **not** combine it with educator plugins (`educator-toolkit`, `edu-core`, `edu-inclusion`, etc.) in the same student-facing space.

## How to Install

### Claude Desktop & CoWork (No Terminal Required)

1. Open **Claude → Plugins → Add from GitHub** and paste `https://github.com/GarethManning/education-agent-skills`.
2. Turn on **`edu-student`** (alone in a dedicated learner workspace).
3. Alternatively, download `edu-student` from the [GitHub Releases page](https://github.com/GarethManning/education-agent-skills/releases) and click **Upload plugin**.

**Claude Code (command line):**

```text
/plugin install edu-student --marketplace GarethManning/education-agent-skills
```

### Google Antigravity (App, IDE & CLI)

- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.

```bash
agy plugin install https://github.com/GarethManning/education-agent-skills/tree/main/plugins/edu-student
```

### OpenAI Codex (App & CLI)

- **Codex App:** Open **Plugins / Marketplace**, add `GarethManning/education-agent-skills`, enable **`edu-student`**, and start a new session.
- **Codex CLI (optional):**

```bash
codex plugin marketplace add GarethManning/education-agent-skills
codex plugin add edu-student@education-agent-skills
```

## Try These Starter Prompts

- *"Help me revise [photosynthesis / causes of WWI / quadratics] — test what I remember before explaining anything."*
- *"I am stuck on this [maths / physics / essay] problem — coach me step by step with small hints, and do not give me the answer."*
- *"Let me teach [mitosis / supply and demand] back to you, challenge any fuzzy parts, then give me an unassisted check."*

## Included Custom Agent

- **`study-coach`** — Warm, brisk standalone learner study coach for edu-student that protects desirable difficulty via retrieve-first gates, explain-first checks, graduated hints, and unassisted readiness verification. *(Select in Antigravity's agent picker or invoke in Claude Code.)*

## For Teachers & Parents: Setting Up Study Mode Safely

- **Two-Room Rule:** Create a separate Workspace or Project named *Study Coach* with **only** `edu-student` enabled so learners never mix coaching gates with teacher authoring tools.
- **Pedagogical guardrail, not a cheat-proof lockdown:** This plugin coaches desirable difficulty inside the session, but students can still switch chats or turn plugins off — pair it with unassisted in-class checks.
- **Age & privacy:** Check school/family policies for under-13/under-16 AI accounts and remind learners not to enter personal or sensitive details.
- **Multi-session skills:** There is no built-in cross-session memory; for `fading-manager` or `weekly-agency-review`, learners can paste a brief summary of their previous session.

## What's Inside

| Skill | Evidence | What It Helps You Do |
| --- | --- | --- |
| **AI Claim Checker** (`ai-claim-checker`) | Moderate | After any AI-generated explanation, require the learner to identify one place it could be wrong, one thing to check, and one source to consult. Builds epistemic vigilance — treats AI output as a claim to evaluate, not truth to absorb. |
| **Confidence Calibration Check** (`confidence-calibration-check`) | Moderate | Capture confidence ratings before and after a learning attempt to identify overconfidence and underconfidence patterns. Use when a student wants to understand how well they actually know something versus how well they think they know it. |
| **Explain-First Interrogator** (`explain-first-interrogator`) | Strong | Require the learner to explain a concept in their own words before the AI evaluates or extends it. Ensures the AI works from the learner's understanding rather than providing an explanation from scratch. |
| **Fading Manager** (`fading-manager`) | Moderate | Track performance across sessions and reduce scaffolding as competence grows. Makes fading visible — the learner knows when scaffolds are removed and why. Use for sustained learning engagement where independence is the goal. |
| **Productive Failure Protocol** (`productive-failure-protocol`) | Strong | Stage exploration before instruction on complex problems. The learner produces two attempted approaches before consolidation — which builds on those attempts, not from scratch. Use for genuinely hard problems where struggle produces deeper learning. |
| **Progressive Hint Ladder** (`progressive-hint-ladder`) | Strong | Provide graduated assistance from abstract conceptual nudge to concrete procedural step, with reflection required before each escalation. Teaches help-seeking as a skill and prevents direct-answer shortcuts. |
| **Retrieve-First Gate** (`retrieve-first-gate`) | Strong | Before any explanation or answer, require the learner to produce a free-recall attempt and confidence rating. Use when a student wants help understanding or reviewing a topic — this skill ensures the AI works from what the learner already knows. |
| **SRL Session Wrapper** (`srl-session-wrapper`) | Moderate | Wrap a learning session in a plan → monitor → reflect cycle. Use at the start of any substantial study session to set goals, mid-session to check strategy, and at session end to consolidate what changed. Builds self-regulated learning as a habit. |
| **Stuck & Error Diagnosis Coach** (`stuck-and-error-diagnosis-coach`) | Moderate | When a learner gets something wrong or feels stuck, require them to diagnose the problem before receiving help. Ensures help targets the actual cognitive breakdown, not just the surface error. |
| **Teach-Back Evaluator** (`teach-back-evaluator`) | Moderate | The learner teaches the concept to the AI, which plays a curious novice peer and identifies gaps through authentic questions. Use when the learner wants to test their understanding — teaching forces a different kind of organisation than studying. |
| **Transfer Bridge** (`transfer-bridge`) | Moderate | After the learner demonstrates understanding of a concept, present near-transfer and far-transfer challenges. Use to test whether learning is portable or task-specific — this is what separates understanding from familiarity. |
| **Unassisted Evidence Checkpoint** (`unassisted-evidence-checkpoint`) | Moderate | After scaffolded practice, run an unassisted check with no AI help. Use to distinguish supported performance from what the learner can currently do independently. |
| **Weekly Agency Review** (`weekly-agency-review`) | Moderate | Review the week using accumulated session evidence — retrieval rates, hint depths, calibration accuracy, transfer and unassisted results. The learner identifies patterns and sets a strategy goal. Use weekly or after a multi-session period. |

## Evidence, Privacy & Limitations

- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality](https://github.com/GarethManning/education-agent-skills/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)](https://github.com/GarethManning/education-agent-skills/blob/main/docs/EXCLUSIONS.md).
- **Learner & educator judgement central:** AI coaching prompts are study supports, not formal assessment or empirically validated interventions.
- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.
- **Full catalog & persona picker:** See [docs/PLUGINS.md](https://github.com/GarethManning/education-agent-skills/blob/main/docs/PLUGINS.md).

<details>
<summary>Maintainer & technical notes</summary>

Generated deterministically from [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills). Do not hand-edit files inside `plugins/edu-student/`; edit canonical sources and run `python3 scripts/build-plugins.py`.

</details>
