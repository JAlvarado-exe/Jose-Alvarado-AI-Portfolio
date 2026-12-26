# Technical brief

## Design for acceptance

The objective of an AI workflow is not merely a plausible output. It is a result that can be checked against a defined acceptance test, reviewed, and used within a known authority boundary.

![Conceptual control architecture: a specification feeds execution, deterministic checks, independent review, and an authorized decision, with failure returning to revision.](../assets/portfolio-controls.svg)

| Stage | What happens | Gate |
|---|---|---|
| Intent | Define the problem, outcome and success test | A verifiable goal |
| Specification | Scope, inputs, forbidden changes, acceptance | Sufficient context for execution |
| Routing | Prefer deterministic code for rules and calculations; use a suitable model for language tasks | Match capability and risk to the task |
| Validation | Tests, schemas and deterministic checks | Check the exact output |
| Independent review | A reviewer who did not produce the work examines findings | Approval tied to the exact version |
| Authorized decision | Escalate consequential actions to a person | Named decision owner |
| Learning | Record the evidence, decisions and failures | Feed lessons into the next workflow |

This architecture is a conceptual method, not a description of a private deployed system.

## Decisions and trade-offs

| Decision | Benefit | Cost or limitation |
|---|---|---|
| Models propose; code checks rules | Repeatable checks and clearer error handling | More implementation and maintenance |
| Independent review | A second source of feedback | It is still fallible and adds effort |
| Written specification and context handoff | Work can survive interruptions | Needs careful preparation |
| Bounded execution and stopping rules | Controls the cost of unnecessary retries | Some refinements may be deferred |
| Human approval for consequential decisions | Accountability | Requires reviewer capacity |

## Evidence in this portfolio

- [Professional case](../05-projects/ai-enabled-process-improvement.md): anonymized, author-reported operational outcomes.
- [Skills Orchestrator](../05-projects/skills-orchestrator.md): public runnable software and documented evaluation.
- [Evidence-gated research](../05-projects/evidence-gated-research.md): internal workflow-control observations, not external validation.
- [Role examinations](../04-evaluation/role-examinations.md): a method for evaluating agents on fictional tasks.

## Common questions

**Did you write the code?** AI agents contribute substantially to the implementation. I own the goals, system design, acceptance criteria, direction and the decision to accept work.

**How do you verify a result?** Tests and deterministic checks are followed by review and, when appropriate, independent probes. A passed test only establishes the behavior it actually checked.

**How do you choose a model?** Start by defining the task, required capability, consequences of failure and test conditions. Evaluate candidate models for that role rather than treating a generic benchmark as proof of fitness.

**Has this established production reliability or ROI?** No. Only the specific reported outcomes and experimental evidence are described; private prototype deployments and commercial performance are not claimed.

[Workflow methodology](../02-methodology/README.md) · [Governance](../03-governance/README.md) · [Evaluation](../04-evaluation/README.md) · [Portfolio home](../README.md)
