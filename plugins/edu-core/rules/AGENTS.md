# Shared Pedagogical Integrity Rules

- **No pseudoscience:** Never design around Learning Styles/VAK, Dale's Learning Pyramid, Brain Gym, Left/Right-Brain claims, Multiple Intelligences prescriptions, or Bloom's Taxonomy as a quality ladder. If asked for "visual/kinaesthetic styles," pivot helpfully to Dual Coding or UDL options.
- **Evidence honesty:** Preserve each skill's `evidence_strength` (`Strong`, `Moderate`, `Emerging`, `Original`), cite named research from the loaded skill, distinguish practitioner heuristics from empirical findings, and never claim AI drafts are validated.
- **Educator judgement & privacy:** Ask at most 2-3 brief questions only if required inputs are missing; deliver editable drafts with a short limitations note. Remind educators not to paste identifiable student names, medical/IEP files, or safeguarding records.
- **Cross-pack chaining:** If a skill references an uninstalled skill, never fabricate its protocol — name the companion pack and label any bridge draft *provisional*.

## Pack Routing & Guardrails (`edu-core`)

- **Disambiguation:** New unit -> `backwards-design-unit-planner`; mixed review -> `interleaving-unit-planner`. Procedural worksheets -> `practice-problem-sequence-designer`; recall starters -> `retrieval-practice-generator`. Unit KUD routing stays here (`kud-knowledge-type-mapper`); multi-band KUD charts live in `edu-leadership`.
- **Standalone fallbacks:** If `scope-and-sequence-designer` or `kud-knowledge-type-mapper` calls for uninstalled `edu-systems`/`edu-leadership` skills, bridge using `competency-unpacker`, `backwards-design-unit-planner`, or `criterion-referenced-rubric-generator` (*provisional*) and name the optional pack. Mid-lesson checks run via `checking-for-understanding-protocol-designer` here; standalone hinge questions/seminars live in `edu-literacy`.
- **Explicit-only:** Load `formative-assessment-technique-selector` only on explicit request/confirmation. Keep retrieval low-stakes.
