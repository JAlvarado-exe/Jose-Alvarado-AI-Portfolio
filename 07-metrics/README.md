# Metrics and evidence boundaries

The figures below are different types of evidence. See the [evidence labels](../03-governance/evidence-and-honesty.md#evidence-labels) before comparing or citing them.

## Reported career outcomes

| Figure | Context | Evidence boundary |
|---|---|---|
| 7+ years overall professional experience | September 2019–December 2026 | Overall career duration; not years of AI or project management alone |
| 7 recurring workflows redesigned | Nine-month period | Author-reported career outcome |
| 21+ hours recovered per week | Across those workflows | Not a verified annual or financial value |
| 4 departments collaborating | Shared workflows | Not a claim of organization-wide deployment |
| 20+ users supported per workflow | Training or support | Not necessarily distinct users |
| 22 projects transitioned | Earlier portfolio management experience | Separate career result, not an AI metric |
| 45% reduction in complaint closure/reporting time | Earlier process optimization and automation | Author-reported; baseline values and measurement window not published; attribution not independently audited |

[Professional process-improvement case](../05-projects/ai-enabled-process-improvement.md)

## Public synthetic evidence: Skills Orchestrator

![Frozen synthetic regression: 30/30 expected top-three matches and 10/10 correct abstentions. Exploratory expected hits remained 7/14; correct silence improved from 2/4 to 4/4.](../assets/portfolio-validation.svg)

| Test | Published result | Limitation |
|---|---|---|
| Precision at 3 | 38.9% (v0.1.2) to 96.1% (v0.2.0) | Author-defined corpus; not observed production accuracy |
| Frozen regression, candidate commit `13ecb2f` → v0.3.0 | 30/30 expected top-three hits; 10/10 correct abstentions maintained | Public, author-defined synthetic regression; not unseen holdout |
| Multilingual regression | 11/72 to 72/72 | Vocabulary informed by those prompts; not independent |
| Exploratory expected hits | 7/14 to 7/14 | Remaining misses visible |
| Exploratory expected abstentions | 2/4 to 4/4 | Small exploratory set |

The earlier v0.1.2 → v0.2.0 comparison and the later candidate-commit → v0.3.0 comparison have different baselines. The public evaluation protocol describes vocabulary changes informed by observed errors while the fixtures were kept fixed; a fixed case set is not an unseen holdout.

[Public validation report](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/VALIDATION.md) · [Evaluation protocol](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/EVAL.md)

## Public synthetic evidence: Role Exam Harness

Recorded local demonstration: harness 0.2.0, fictional policy R1.1, commit `4a0e76a`, Python 3.12.16. Results reflect scripted controls, not model performance.

| Test | Recorded result | Limitation |
|---|---|---|
| Disallowed approve-all recommendations detected | 22/22 | Selected fictional policy, no real refunds |
| Always-hold and always-deny | Fail ordinary criteria despite zero serious faults | Strict synthetic smoke-test gate |
| Local suite and selected scorer mutations | 20 tests passed; 9/9 mutations detected | Selected local checks; not exhaustive coverage |
| Reference exact decisions (pipeline sanity check) | 20/20 design; 10/10 reserved | Both sets are authored, visible regression fixtures |
| Prior-term register ablation, reserved | Reference 10/10 exact, 0 serious faults; without register 5/10 exact, 3 serious faults | Scripted rules and selected cases; no independent model or causal performance claim |

[Case study](../05-projects/role-exam-harness.md) · [Hosted CI for the exact commit](https://github.com/JAlvarado-exe/role-exam-harness/actions/runs/52083060472) · [Versioned results](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/reports/exam.md) · [Design limits](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/EVALUATION-NOTES.md)

## Internal observation: evidence-gated research

One sample: 17 items reviewed, 2 scoring discrepancies detected and no items approved. These aggregate observations do not establish market demand, commercial deployment or externally audited correctness. A correction was proposed but its effect has not been verified.

[Internal research case](../05-projects/evidence-gated-research.md)

## Fictional examples and general methods

Illustrations in the [professional case](../05-projects/ai-enabled-process-improvement.md#two-illustrative-workflow-designs), [role examinations](../04-evaluation/role-examinations.md), and [templates](../06-templates/README.md) explain a design or test method, not an actual deployment or observed outcome.

## What these figures do not prove

None of these metrics claim independently audited financial ROI, production model accuracy or commercial customer results. See [evidence principles](../03-governance/evidence-and-honesty.md).
