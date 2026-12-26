# Evaluation

This section shows how a model is examined before it gets a role, and how the examination itself is checked.

## Why a model takes an exam first

A model that writes well can still move money or release information that should stay put. A vendor benchmark does not answer the question that matters here: can this model do this job, under these rules, without serious harm?

So a role is treated like a position in a regulated process. Nobody holds it until they show evidence on the tasks of that position.

| Without an exam | With an exam |
|---|---|
| The model is chosen by reputation or price | The model is chosen by results on the role's own cases |
| A serious error can go undetected | Some serious errors are exposed in fictional cases |
| "It seems good" | A count of items, faults and their causes |
| The largest model everywhere, to feel safe | The smallest model that passes, per role |

## The path to a role

```mermaid
flowchart LR
  A["Define the role"] --> B["Write fictional cases"]
  B --> C["Check the exam itself"]
  C --> D["Run candidate models"]
  D --> E{"Any serious fault?"}
  E -->|Yes| F["Fail: find the cause"]
  F --> G["Fix model, tools or exam"]
  G --> C
  E -->|No| H["Eligible for the role"]
```

Eligible is not the same as appointed. Passing shows that the model handled these cases. It does not show that it will handle every case.

## Pages

| Page | What it covers |
|---|---|
| [Role examinations](role-examinations.md) | Method and an illustrative pass rule |

## Principles

1. **One serious fault fails.** A high average does not buy back money or information that left when it should not.
2. **The exam is a suspect.** A failed item is checked against the answer key before it is charged to the model.
3. **Code keeps what code can keep.** If a register kept by code removes a class of errors, the register wins over a larger model.
4. **A result is tied to its conditions.** Model, tools, cases and date. Change one and the result has to be earned again.
5. **A self-report is a claim.** A model that says it finished is checked by something else.

## Status

The role-examination method uses fictional situations and checks its own assumptions. The example cases do not demonstrate production performance.

The evidence rules behind these pages are shared with the rest of the portfolio.

Related: [staged workflow](../02-methodology/staged-workflow.md), [evidence and honesty](../03-governance/evidence-and-honesty.md), [metrics](../07-metrics/README.md).

## Why it matters to a business

A company would not give signing authority to a new hire on the strength of a resume. The same control applies to a model, and it also shows where a cheaper model is enough.
