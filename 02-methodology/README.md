# Methodology

How can a team move from intent to a result it can accept? This method connects specification, execution, verification and learning.

## The problem

AI agents produce code and text quickly. Speed alone does not tell anyone whether the result is right. These methods define what "right" means before work starts, who checks it, what it costs and what happens after a failure.

AI agents contribute substantially to implementation. My focus is the design and control of the work.

## One flow

```mermaid
flowchart TD
    A["Define the success test"] --> B["Route: model and effort"]
    B --> C["Execute from a written specification"]
    C --> D["Verify: deterministic, evidence, independent"]
    D -->|satisfied| G["Authorized decision"]
    D -->|blocked| F["Classify the failure"]
    F --> B
    F --> H["Record a lesson"]
    G --> H
    H --> A
```

The [three verification layers](staged-workflow.md#three-verification-layers) precede the authorized decision. Independence, acceptance, and approval are distinct.

## The methods

| Method | Question it answers | Page |
|---|---|---|
| Staged workflow | How is each task run and checked? | [staged-workflow.md](staged-workflow.md) |
| Agent handoff (mailbox) | How do two AI systems exchange work with a traceable record? | [agent-mailbox.md](agent-mailbox.md) |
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
- [Metrics](../07-metrics/README.md): evidence sources, scope and limitations.

## Limits

These are practical design methods, not a controlled comparison against another team or method. The public examples and reported outcomes have their own evidence boundaries.

## Operational implications

Buying AI capacity is easy. Turning it into work that can be trusted takes process: clear acceptance, independent checks and a record of what failed. These pages show that process.
