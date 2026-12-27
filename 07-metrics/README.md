# Metrics and evidence boundaries

The figures below are different types of evidence. See the [evidence labels](../03-governance/evidence-and-honesty.md#evidence-labels) before comparing or citing them.

## Reported career outcomes

| Figure | Context | Evidence boundary |
|---|---|---|
| 7 recurring workflows redesigned | Nine-month period | Author-reported career outcome |
| 21+ hours recovered per week | Across those workflows | Not a verified annual or financial value |
| 4 departments collaborating | Shared workflows | Not a claim of organization-wide deployment |
| 20+ users supported per workflow | Training or support | Not necessarily distinct users |
| 22 projects transitioned | Earlier portfolio management experience | Separate career result, not an AI metric |
| 45% reduction in complaint closure/reporting time | Earlier process optimization and automation | Author-reported; baseline, timeframe and attribution need interview explanation |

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

## Internal observation: evidence-gated research

One sample: 17 items reviewed, 2 scoring discrepancies detected and no items approved. These aggregate observations do not establish market demand, commercial deployment or externally audited correctness. A correction was proposed but its effect has not been verified.

[Internal research case](../05-projects/evidence-gated-research.md)

## Fictional examples and general methods

Illustrations in the [professional case](../05-projects/ai-enabled-process-improvement.md#two-illustrative-workflow-designs), [role examinations](../04-evaluation/role-examinations.md), and [templates](../06-templates/README.md) explain a design or test method, not an actual deployment or observed outcome.

## What these figures do not prove

None of these metrics claim independently audited financial ROI, production model accuracy or commercial customer results. See [evidence principles](../03-governance/evidence-and-honesty.md).
