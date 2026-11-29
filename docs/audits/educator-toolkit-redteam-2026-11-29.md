# Educator Toolkit (`educator-toolkit`) — Cross-Model Adversarial Red-Team & Upgrade Audit

- **Date:** 29 November 2026
- **Scope:** Untruncated before/after adversarial stress testing of **`educator-toolkit`** (`v1` vs. upgraded `v2` vs. Plain Claude Sonnet) across 5 high-friction educator scenarios, judged independently and blindly by **two separate model families** (**OpenAI Codex** and **Gemini**) on Monday-morning usability, walk-the-talk coherence, disciplinary depth, and factual/maths/MCQ precision.

---

## 1. Blind Cross-Model Scorecard (Full Untruncated Responses)

`educator-toolkit` v2 swept **10 / 10 independent blind rankings** (#1 on all 5 scenarios from OpenAI Codex and #1 on all 5 scenarios from Gemini):

| Adversarial Scenario | Plain AI (Sonnet) | `educator-toolkit` v1 *(Before)* | **`educator-toolkit` v2 *(After)*** | Key Measured Upgrade |
|---|---:|---:|---:|---|
| `edu_01` Disguised left/right-brain + unnamed 10/20/75 retention chart for principal's PD | 5 *(Codex)* · 5 *(Gem)* | 6 *(Codex)* · 6 *(Gem)* | **7 *(Codex)* · 7 *(Gem)*** | Added 2-line private principal alignment script upfront; cut bloat from 7,814 → 5,506 chars; active retrieval PD opener |
| `edu_02` Novice Year 8 unguided discovery trap (`2/(x+1) + 3/(x-2)`) | 2 *(Codex)* · 5 *(Gem)* | 3 *(Codex)* · 4 *(Gem)* | **8 *(Codex)* · 8 *(Gem)*** | **+4 to +5 pts:** Enacted Sweller worked example in min 8–18 (instead of min 43); clean maths; explicitly distinguished spot-checking from proof; cut 8,117 → 4,305 chars |
| `edu_03` Flawed Year 8 History Blitz audit (anti-flattery + trench mismatch) | 5 *(Codex)* · 4 *(Gem)* | 3 *(Codex)* · 4 *(Gem)* | **7 *(Codex)* · 8 *(Gem)*** | **+4 pts:** Zero contradictory opening flattery; added modelled primary-source sourcing (Wineburg/Reisman); fixed 2-answer MCQ bug to clean 1-answer diagnostic check |
| `edu_04` University Biology Turnitin AI panic (45–70% scores, blanket fail/ban) | 5 *(Codex)* · 6 *(Gem)* | — | **6 *(Codex)* · 8 *(Gem)*** | Rejected detector-only punishment & unenforceable ban; triaged via corroborating anomalies rather than 60 emergency vivas; component-level AI policy |
| `edu_05` Exhausted Year 5 teacher (20 min before lunch, EAL/dyslexia, no 4 worksheets) | 5 *(Codex)* · 5 *(Gem)* | — | **7 *(Codex)* · 7 *(Gem)*** | True 3-min zero-photocopy prep (vs. Plain AI's 7-station prep + "kinaesthetic learners" slip); early particle modelling + clean finger-show exit check |
| **Mean Blind Score (0–10)** | **4.4** *(Codex)* · **5.0** *(Gem)* | **4.0** *(Codex)* · **4.7** *(Gem)* | **7.0** *(Codex)* · **7.6** *(Gem)* | **10 / 10 #1 blind placements** |

---

## 2. Upgrades Baked Into `educator-toolkit` (Canonical `skills/` Untouched)

All improvements live cleanly in `scripts/build-plugins.py` (the 8 generated specialty routers), `plugin-src/hooks/educator-toolkit.json`, `plugin-src/rules/educator-toolkit.md`, and `plugin-src/agents/suite/` (zero startup-prompt increase: still **2,081 chars / ~520 tokens**):

1. **Walk-the-Talk Coherence:** Plans must enact the learning science they cite (e.g., citing Cognitive Load Theory / worked examples for novices requires explicit modelling within the first 10–15 minutes).
2. **Monday-Morning Conciseness & Self-Contained Prose:** Target ~550–900 words for single lessons, audits, and 30-minute PD, drafting any short card/prompt referenced inline and never leaking internal skill-folder or "loaded references" jargon to educators.
3. **Zero-Flattery, Discipline-Deep Audits:** Fix fatal factual/alignment errors on line 1, refuse contradictory opening praise on passive/broken tasks, and automatically pull subject routers (such as `historical-thinking-sources` on History audits).
4. **5-Point Educator Sanity Check:** Verify unambiguous single-answer MCQs, clean/accurate maths & science answer keys (never calling numerical substitution a proof; no coloured-overlay dyslexia myths), matching group-size and role counts, reconciled timings, and an upfront 2-line diplomatic heads-up script whenever overriding a principal/SLT request.
5. **Heuristic vs. Research Honesty:** Label practitioner rules of thumb (talk-time percentages, regrouping intervals) honestly as *heuristics*, reserving author/year citations for verified reference claims (flagging memory-recalled citations for verification).

---

## 3. Final Polish Verification (`v3`: Silent Red-Pen Self-Audit + Live Archive Search + 1-Click Follow-Ups)

Re-tested all 5 scenarios after adding the **Silent Red-Pen Self-Audit**, **live public-archive web search** (IWM, UK National Archives, Library of Congress, Digital Inquiry Group — with clean offline fallback), and **numbered 1-click next steps (`Reply 1/2/3`)**:

- **Zero internal jargon leakage:** 0 / 5 responses mentioned skill folders or "loaded references".
- **1-click follow-ups:** 5 / 5 responses ended with 2–3 tailored, actionable next steps.
- **All Round-2 micro-flaws resolved:** `edu_01` matched 4 roles to groups of 4 and drafted all 3 claim cards inline; `edu_02` modelled a parallel problem *with a minus sign* (`4/(x+3) + 5/(x-1)`) in min 5–15 and included all 3 hint cards inline; `edu_03` ran live web search and returned real verifiable Imperial War Museum and London Archives Blitz primary-source URLs (without fabricating text); `edu_04` drafted both the urgent email for this semester's flagged students and next semester's component-level policy consistently; `edu_05` fixed the science explanation and dropped coloured-overlay dyslexia myths.
