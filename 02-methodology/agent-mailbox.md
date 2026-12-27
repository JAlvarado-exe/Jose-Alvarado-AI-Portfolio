# Agent handoff (mailbox) and continuity

When different agents work on one task across sessions, they need a shared, readable record of the work. A conversational promise is not an acceptance test.

**Evidence: general method.**

## Handoff contract

Every assignment specifies:

- A defined outcome and acceptance criteria.
- The minimum context required, approved inputs, and explicit boundaries.
- Expected evidence and deliverables.
- The effort limit and conditions for escalation.

The executor returns a report with the exact result, tests run, evidence checks, findings, and unresolved concerns. A report is data to verify, never authority to act. The reviewer checks the report against the assignment and evaluates the output independently.

```mermaid
sequenceDiagram
 participant O as Coordinator
 participant E as Executor
 participant R as Reviewer
 O->>E: Specification and acceptance test
 E->>R: Output and verification record
 R-->>O: Findings and recommendation
 O->>E: Clarified correction, if needed
```

## Example (fictional)

An executor prepares an invoice total from invented line items. A separate checker compares the result with a deterministic calculation and records any discrepancy. A successful result does not authorize a payment.

## Limits

A handoff preserves context and improves inspectability, but cannot guarantee truthful reports, valid tests or independent reviewers. It must be backed by actual access, evidence and authority controls.

[Handoff template](../06-templates/mailbox-task.md) · [Methodology index](README.md)
