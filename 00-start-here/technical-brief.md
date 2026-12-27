# Technical brief

## Design for acceptance

The objective of an AI workflow is not merely a plausible output. It is a result that can be checked against a defined acceptance test, reviewed, and used within a known authority boundary.

![Conceptual control architecture: a specification feeds execution, deterministic checks, independent review, and an authorized decision, with failure returning to revision.](../assets/portfolio-controls.svg)

**Evidence: general method.** This is a conceptual control architecture, not a description of a private deployed system.

| Stage | What happens | Gate |
|---|---|---|
| Intent | Define the problem, outcome and success test | A verifiable goal |
| Specification | Scope, inputs, forbidden changes, acceptance | Sufficient context for execution |
| Routing | Prefer deterministic code for rules and calculations; use a suitable model for language tasks | Match capability and risk to the task |
| Execution | Produce the artifact and a verification record | Output matches the specification |
| Verification | Test behavior; check claims and sources; review independently | Evidence and review tied to the exact version |
| Authorized decision | Escalate consequential actions to a person | Named decision owner |
| Learning | Record evidence, decisions and failures | Feed lessons into the next workflow |

See the [three verification layers](../02-methodology/staged-workflow.md#three-verification-layers).

## Responsibility and authority

In my independent projects, I own the problem definition, design, acceptance criteria, direction, and decision to accept the work. AI agents contribute substantially to the code and documentation. A typical responsibility split is:

| Role | Responsibility | Boundary |
|---|---|---|
| Human problem owner | Set outcomes, design controls, establish acceptance, prioritize trade-offs | Own the final decision |
| Executor agent | Draft code, documents, or analysis within the specification; report results and gaps | May not authorize its own work |
| Deterministic checks | Enforce explicit rules and test expected behavior | No judgment beyond the implemented rules |
| Independent reviewer | Examine the exact result and evidence without having authored it | Findings and recommendations, not unrestricted authority |
| Authorized human decision maker | Accept consequential work and approve publication or other critical actions | Scope and version of the decision are recorded |

Roles can be assigned differently by risk and organization. Independence is a procedural separation of roles, not evidence that model errors are statistically independent or that a human auditor approved the result. See [authority levels](../03-governance/authority-levels.md) and [change control](../03-governance/change-control.md).

## Decisions and trade-offs

| Decision | Benefit | Cost or limitation |
|---|---|---|
| Models propose; code checks rules | Repeatable checks and clearer error handling | More implementation and maintenance |
| Independent review | A second source of feedback | It is still fallible and adds effort |
| Written specification and context handoff | Work can survive interruptions | Needs careful preparation |
| Bounded execution and stopping rules | Controls the cost of unnecessary retries | Some refinements may be deferred |
| Human approval for consequential decisions | Accountability | Requires reviewer capacity |

## Evidence in this portfolio

- [Professional case](../05-projects/ai-enabled-process-improvement.md): reported career outcomes.
- [Skills Orchestrator](../05-projects/skills-orchestrator.md): public runnable software and documented synthetic evaluation.
- [Role Exam Harness](../05-projects/role-exam-harness.md): offline scripted exam, explicit authority limits, evaluator mutation tests, and authored regression results.
- [Evidence-gated research](../05-projects/evidence-gated-research.md): internal workflow-control observations.
- [Role examinations](../04-evaluation/role-examinations.md): a method for evaluating agents on fictional tasks.

## Common questions

**Did you write the code?** AI agents contribute substantially to implementation. I define the objectives and direction, and decide what is accepted.

**How do you verify a result?** Deterministic checks, evidence review and independent probes are used according to risk. A passed test establishes only the behavior it actually checked.

**How do you choose a model?** Start with task requirements, consequences of failure and test conditions. Evaluate candidate models for that role instead of treating a generic benchmark as proof of fitness.

**Has this established production reliability or ROI?** No. See the [evidence boundaries](../07-metrics/README.md) for the reported outcomes and experimental results.

[Workflow methodology](../02-methodology/README.md) · [Governance](../03-governance/README.md) · [Evaluation](../04-evaluation/README.md) · [Portfolio home](../README.md)
