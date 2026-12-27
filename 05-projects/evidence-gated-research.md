# Evidence-gated research — archived observation

**Evidence: internal observation, author-reported.** This is not a commercial deployment or market-validation claim.

## Why I built the workflow

AI research can generate attractive ideas faster than a reviewer can verify them. A confident summary or a high score is not evidence. I wanted a repeatable process that separated discovery from approval.

## Design

I designed a scheduled research and review workflow: collect independently, check new claims against primary evidence, identify duplicates, recompute rubric scores, and hold or reject items that do not meet the acceptance criteria.

```mermaid
flowchart TD
  A[Independent research] --> B[Evidence and duplicate checks]
  B --> C[Recompute the rubric]
  C --> D[Independent review]
  D --> E{Evidence sufficient?}
  E -->|Yes| F[Candidate for human decision]
  E -->|No| G[Hold or reject]
  F --> H[Record feedback]
  G --> H
```

## Findings and corrective action

| Observation | Status |
|---|---|
| Items evaluated | 17 in one internal review sample |
| Scoring discrepancies identified | 2 in that sample |
| Items approved | 0 in that sample |
| Subsequent scoring issue | Recurrence identified in a later review |
| Corrective action | Clearer criteria and a comparable follow-up sample proposed |
| Correction and impact | Not yet verified |

A discrepancy is evidence that the control identified a mismatch, not a measure of all errors the workflow might have missed.

## How to close the loop

**Evidence: general follow-up method, not a completed result.** Define the corrected rule, freeze a comparable set of cases, score independently with the updated rubric, compare discrepancies by criterion, and record unresolved differences. Report acceptance only when the new evidence supports it. Do not treat a higher score or fewer flagged items alone as proof that the underlying research became more accurate.

## Evidence boundary

The underlying workflow records, prompts, scoring details, and business ideas are not published. The aggregate observations do not establish research accuracy, market demand, or model performance. A correction was proposed; its implementation and outcome have not been verified.

The transferable skill is a quality-improvement loop: specify the evidence, separate execution from review, identify a discrepancy, propose a correction, and test it on a subsequent sample.

[Project index](README.md) · [Evaluation method](../04-evaluation/README.md)
