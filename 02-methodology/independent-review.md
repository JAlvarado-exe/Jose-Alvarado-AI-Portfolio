# Independent review

What you get here: how work is checked by something that did not produce it, and why approval is tied to one exact version.

## The problem

An author, human or model, reads its own work with the same assumptions that produced it. A context full of the history of a task tends to confirm what it already believes.

## The method, step by step

1. The author finishes a change and runs the tests.
2. Deterministic checks run on a server.
3. A model in a clean context reviews the change. It did not write it.
4. The review names the exact version that will be merged.
5. Findings are sorted by severity.
6. Any later change, even to text, voids the approval.
7. Protected areas also need the owner in person.

```mermaid
flowchart TD
    A["Change ready"] --> B["Checks on a server"]
    B -->|fail| A
    B -->|pass| C["Clean-context review of exact version"]
    C -->|findings| A
    C -->|approve| D{"Protected area?"}
    D -->|yes| E["Owner approves in person"]
    D -->|no| F["Merge that version"]
    E --> F
```

## What each check is for

| Check | Sees | Does not see |
|---|---|---|
| Tests | Behavior that was written into a test | Missing cases |
| Deterministic checks | Format, completeness, provenance | Meaning |
| Clean-context review | Logic, gaps, weak claims | Everything, with certainty |
| Owner | Whether this should happen at all | Fine detail at volume |

## What the reviewer receives

- The specification and the success test.
- The exact change.
- The test results.
- No account of why the author believes it is right.

## Example (fictional)

A reviewer discovers that a small wording change altered the expected behavior of a test. The lesson is to recheck the actual version proposed for acceptance, rather than exempting a change because it seems small.

## Severity and next step

| Finding | Response |
|---|---|
| Critical | Fix and review again |
| Minor | Fix without a new round of debate |
| Improvement | Record it for a later version |

A fix creates a new version, so the approval must refer to that version.

## How to adopt it in another company

1. Separate the author from the approver, for people and for models.
2. Make the merge tool refuse an approval that refers to an older version.
3. Run checks on a server, not on the author's machine.
4. List the protected areas in writing and name their owner.
5. Keep review reports. Use the [review report template](../06-templates/review-report.md).

## Cost

Independent review consumes time and effort. Group related work when appropriate, while preserving clear acceptance criteria and accountability.

## Why it matters to a business

This is segregation of duties applied to AI output. The goal is to ensure what is accepted is exactly what was examined. Technical enforcement and testing are required; a reviewer can still miss defects.

See also [change control](../03-governance/change-control.md).
