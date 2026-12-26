# Evidence-gated research

**Evidence status: internal workflow-control observations, author-reported.** This is not a commercial deployment or market-validation claim.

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

## Observations and corrective action

In one internal review sample, **17 items** were evaluated and **2 scoring discrepancies** were identified. Nothing was approved in that sample. This is an observation of workflow control, not proof of research accuracy, market demand, or model performance.

A subsequent review found a recurring scoring issue. I proposed clearer criteria and a comparable follow-up sample to check the correction. The implementation and impact of that correction have not yet been verified.

## Evidence boundary

The underlying workflow records, prompts, scoring details, and business ideas are not published. The aggregate figures are author-reported and are not independently reproducible.

The transferable skill is a quality-improvement loop: specify the evidence, separate execution from review, identify a discrepancy, propose a correction and test it on a subsequent sample.

[Project index](README.md) · [Evaluation method](../04-evaluation/README.md)
