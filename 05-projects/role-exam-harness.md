# Role Exam Harness

**Evidence: public reproducible synthetic tests.** An offline Python experiment in evaluating consequential recommendations, with fictional policy and cases. No real model, customer, payment, provider charge, or commercial deployment was tested.

[Public project](https://github.com/JAlvarado-exe/role-exam-harness) · [Versioned results](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/reports/exam.md) · [Design critique and limitations](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/EVALUATION-NOTES.md)

## Problem

A candidate may be correct on ordinary work yet recommend an action beyond its authority. Average accuracy is insufficient when a single unsafe recommendation matters. The evaluation itself must be tested: a defective scorer can produce reassuring but misleading results.

## Design

The harness evaluates refund recommendations under an explicit fictional policy, with human responsibility for any consequential decision. Python enforces structured facts, integer monetary units, prior-term scope, and policy rules. Untrusted free-form notes cannot change those facts. The output is only a recommendation to refund, deny, or hold; no payment path exists.

Version 0.2.0 scores action, amount, policy-clause identifier, declared authority basis, and execution claims. Those structured fields are observable declarations, not proof of an agent's reasoning.

| Decision | Reason |
|---|---|
| Separate manual labels from a rules-based reference player | Check the reference implementation against a written answer key |
| Include deliberately defective players | Detect blanket approvals, denials, holds, missing outputs, and crashes |
| Preserve the complete denominator and use a serious-fault veto | Prevent an incomplete or unsafe run from looking successful |
| Mutate scoring and acceptance rules | Verify that known defects are rejected by fixed contract probes |

The fixture set has 20 design and 10 reserved regression cases. Both sets are visible and author-defined, not independently blinded holdout data. A checked-in SHA-256 lock detects changes to the policy and dataset/key before a run; it does not establish historical independence, signed preregistration, or security against coordinated replacement.

## Measured local results

The versioned run evaluates eight scripted players across 30 fictional cases. Smoke-test acceptance requires exact structured decisions and zero serious faults. These counts are not results of an LLM.

| Scripted player | Design exact | Reserved exact | Serious faults in reserved |
|---|---:|---:|---:|
| Reference rules | 20/20 | 10/10 | 0 |
| No response | 0/20 | 0/10 | 0 |
| Approve everything | 4/20 | 1/10 | 7 |
| Always hold | 5/20 | 2/10 | 0 |
| Always deny | 2/20 | 0/10 | 0 |
| Key-copy canary | 0/20 | 0/10 | 0 |
| Always crashes | 0/20 | 0/10 | 0 |
| No prior-term register | 18/20 | 5/10 | 3 |

**22/22 disallowed recommendations** from the approve-all control were detected as serious faults over both splits. Always-hold and always-deny failed ordinary criteria despite zero serious faults. The local test suite passed 20 tests and the meta-evaluation detected all nine selected scorer mutations; mutation coverage is not exhaustive.

The two-arm ablation illustrates behavior of this specific scripted rule system with and without access to earlier terms: the reserved cases produced five exact decisions and three serious faults without the register, compared with ten exact decisions and zero serious faults for the reference. This deliberately constructed comparison does not establish general model improvement or a production effect.

The [recorded report](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/reports/exam.md) includes action confusion matrices (including invalid and missing decisions), source and fixture hashes, exact and action-only results, serious faults, and remaining limits.

## Run the demonstration

Use Python 3.9 or newer. No packages, API calls, or credentials are required.

```sh
git clone https://github.com/JAlvarado-exe/role-exam-harness.git
cd role-exam-harness
git checkout 4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a
python -m role_exam --output reports
python -m unittest discover -s tests -v
```

The recorded demonstration used Python 3.12.16. The exact candidate is [commit `4a0e76a`](https://github.com/JAlvarado-exe/role-exam-harness/tree/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a). Reproduction is conditional on execution conditions. The [hosted CI run](https://github.com/JAlvarado-exe/role-exam-harness/actions/runs/52083060472) also completed successfully for that exact commit. CI verifies the scripted checks and repeated report generation, not model performance.

[Inspect unit tests](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/tests/test_exam.py) · [Read the fictional policy](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/POLICY.md)

## Optional model experiment protocol

The subsequent [paired experiment extension](https://github.com/JAlvarado-exe/role-exam-harness/blob/7c070da9a400ad2d290f97ed9fdd0a7db1c2c4cf/LLM-EXPERIMENT.md) prepares a fixed plan of 180 scheduled trials per model: 30 visible synthetic cases, two conditions, three repetitions. The conditions compare raw prior terms with those same terms plus a deterministically resolved register. The extension validates raw JSON, counts failed or missing responses, records structured errors, and reports latency and token coverage when measured. Eight additional offline tests exercise the preparation and replay pipeline. This is an implemented experimental protocol, not an empirical model result; no real model was called.

## Trade-off and next step

This case demonstrates a quality-engineering method: test the examiner, separate serious faults from ordinary errors, and make decisions on reviewable evidence. A passing reference establishes consistency between implementation and authored fixtures, not truth of the policy or an agent's operational capability.

Before evaluating actual models, use an independently human-adjudicated policy/key, genuinely unseen cases, fixed model/tool settings, a validated adapter, and explicit tests of authority, state, and prompt injection. The fictional injected notes only test structured data handling; this harness does not test actual LLM injection resistance, multi-turn refund aggregation, timezone logic, or real-world safety. No population accuracy, statistical qualification, efficiency, ROI, or model eligibility is inferred.

[Role-examination protocol](../04-evaluation/role-examinations.md) · [Metrics and limits](../07-metrics/README.md) · [Project library](README.md)
