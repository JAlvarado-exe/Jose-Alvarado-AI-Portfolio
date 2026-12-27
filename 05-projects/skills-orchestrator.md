# skills-orchestrator

**Evidence: public synthetic evidence.** A public tool that finds, on the local disk, the instructions that apply to the task an AI agent is about to do.

Repository: <https://github.com/JAlvarado-exe/skills-orchestrator> (MIT license).

## Problem

Agents can use written skills and methods. A collection soon grows past what an agent can hold in view. The agent then misses a relevant one, or loads many that add noise.

## For whom

People who work with AI agents across several projects and keep their own library of instructions.

## Solution

A library in Python that searches the registry offline and returns only the pertinent entries. It stays silent when nothing fits.

![Task description flows into offline search. A confident match returns a few entries for the agent to read; otherwise the tool stays silent.](../assets/portfolio-routing.svg)

## Key decisions

| Decision | Reason |
|---|---|
| Standard library only, no network at run time | No additional runtime dependencies for search |
| Confidence thresholds calibrated and checked on author-defined case subsets | Noisy results are worse than none; the public cases are regression evidence |
| Translation vocabulary, tried in 12 languages | Tasks are not always written in English |
| Owner approval on workflow phases that ask for it | A person stays in control |

## Evidence

Synthetic corpus of 45 skills and 40 cases: 30 that should return a skill, 10 that should stay silent. Precision at 3 measures how many of the top three retrieved results are relevant. The v0.1.2 baseline below is the earlier retrieval comparison, not the candidate-commit baseline in the later validation report.

![Precision at 3 rose from 38.9% in v0.1.2 to 96.1% in v0.2.0 on the synthetic corpus, shown on a zero-to-100% scale.](../assets/portfolio-precision.svg)

| Measure | Version 0.1.2 | Version 0.2.0 |
|---|---|---|
| Precision at 3 | 0.389 | 0.961 |
| Hit at 3 | 1.000 | 1.000 |
| Correct silence | 0 of 10 | 10 of 10 |
| Forbidden results shown | 7 | 0 |

**v0.3.0 public validation (released November 18, 2026):** From candidate commit `13ecb2f` to v0.3.0, the frozen regression suite kept hit at 3 at 30/30 and correct silence at 10/10. A separate multilingual vocabulary corpus went from 11/72 to 72/72, but those phrases were used to fit the vocabulary; this is regression evidence, not an independent test. See the [validation report](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/VALIDATION.md). The exploratory expected-hit set remained 7/14; correct silence improved from 2/4 to 4/4. These results do not establish real-world accuracy.

## Try the public workflow

From the project README, with Python 3.9 or newer:

```sh
git clone https://github.com/JAlvarado-exe/skills-orchestrator.git
cd skills-orchestrator
git checkout f4d1c4e717451f14391f6fed85b19e7a108df91f
python -m orchestrator find "plan field interviews" --config examples/field-study/config.json
```

The example uses the included local registry. The result is a workflow reference and a local overview; it does not execute an external business action. See the full demonstration below for the approval boundary between phases.

- [Runnable workflow demonstration](https://github.com/JAlvarado-exe/skills-orchestrator/tree/f4d1c4e#try-a-real-workflow)
- [Evaluation protocol](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/EVAL.md) and [validation results](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/VALIDATION.md)
- [Security model](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/SECURITY.md) and [adapter status](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/ADAPTERS.md)

The adapter documentation distinguishes observed live listing in Claude Code from adapters present or documented for other platforms. A documented integration is not an independently verified deployment.

### Multi-entry retrieval and abstention

The field-study example above explains the workflow, but a single-entry registry does not demonstrate selection. The public evaluation fixture provides a larger test. On December 27, 2026 the following two commands were run locally at commit `f4d1c4e717451f14391f6fed85b19e7a108df91f` using Python and the isolated fixture configuration:

```sh
python -m orchestrator find "the page shows errors in the browser console and some network requests fail" --config tests/fixtures/eval/config.json -k 3
python -m orchestrator find "good morning, how is your day going so far" --config tests/fixtures/eval/config.json -k 3
```

Relevant excerpts from the observed output (local paths omitted):

```text
registry rebuilt: 48 entries
5.81  eng-skills/browser-devtools-testing  SKILL cold
```

```text
NO CONFIDENT MATCH
```

The fixture registry reported 48 entries including discovered and catalog entries; the published evaluation describes 45 synthetic skills. These are distinct registry and corpus counts, not competing accuracy measures. The two examples come from the authored regression set: one demonstrates retrieval and the other abstention, not generalization to unseen requests.

## Status and limits

Published with a change log and continuous integration.

- The synthetic corpus is small and was author-defined. The [versioned protocol](https://github.com/JAlvarado-exe/skills-orchestrator/blob/f4d1c4e/docs/EVAL.md) describes vocabulary changes prompted by observed failures on fixed cases. Treat these results as regression checks, not unseen holdout or real-world quality evidence. A frozen fixture is not evidence that candidate behavior was frozen before observing it.

## Business value

The tool can help surface relevant instructions without loading the whole library. Search runs offline; the results above do not establish selection accuracy in real work.
