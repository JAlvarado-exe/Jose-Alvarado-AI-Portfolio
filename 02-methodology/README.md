# Methodology

What you get here: a map of the working methods and how they connect into one flow.

## The problem

AI agents produce code and text quickly. Speed alone does not tell anyone whether the result is right. These methods define what "right" means before work starts, who checks it, what it costs and what happens after a failure.

AI agents contribute substantially to implementation. My focus is the design and control of the work.

## One flow

```mermaid
flowchart TD
    A["Define the success test"] --> B["Route: model and effort"]
    B --> C["Execute from a written specification"]
    C --> D["Verify in three layers"]
    D -->|pass| E["Independent review of the exact version"]
    D -->|fail| F["Classify the failure"]
    F --> B
    E --> G["Authorized acceptance"]
    F --> H["Record a lesson"]
    H --> A
```

## The methods

| Method | Question it answers | Page |
|---|---|---|
| Staged workflow | How is each task run and checked? | [staged-workflow.md](staged-workflow.md) |
| Agent mailbox | How do two AI systems work together without a human messenger? | [agent-mailbox.md](agent-mailbox.md) |
| Independent review | Who checks work that the author cannot judge? | [independent-review.md](independent-review.md) |
| Lessons loop | How does a failure become a permanent control? | [lessons-loop.md](lessons-loop.md) |

## Where the ideas come from

The background is industrial engineering and project management in regulated industries. The habits carry over directly.

| Process habit | Applied to AI work |
|---|---|
| Acceptance criteria before production | A success test a machine can run |
| Segregation of duties | The author does not approve the work |
| Root cause and corrective action | Lesson, rule and test |
| Cost of quality | Cheapest check first |

## Related pages

- [Governance](../03-governance/README.md): authority, data, change control and evidence.
- [Evaluation](../04-evaluation/README.md): how models are examined before they get a role.
- [Templates](../06-templates/README.md): documents to copy.
- [Metrics](../07-metrics/README.md): every number, its date and its limit.

## Limits

These are practical design methods, not a controlled comparison against another team or method. The public examples and reported outcomes have their own evidence boundaries.

## Why it matters to a business

Buying AI capacity is easy. Turning it into work that can be trusted takes process: clear acceptance, independent checks and a record of what failed. These pages show that process.
