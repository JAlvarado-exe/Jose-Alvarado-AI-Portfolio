# Independent review

**Evidence: general method.**

## The problem

An author, human or model, reads its own work with the same assumptions that produced it. A context full of the history of a task tends to confirm what it already believes.

## The method, step by step

1. The author finishes a change and runs the tests.
2. Deterministic checks and evidence checks run against the exact candidate.
3. A reviewer who did not author the change examines it in a clean context.
4. The review identifies the exact version and classifies findings by severity.
5. Blocking findings must be addressed; rerun checks and review the changed version.
6. An authorized decision maker applies the [authority levels](../03-governance/authority-levels.md). Critical actions and protected areas require the owner.
7. Any further change, even to text, voids the approval.

```mermaid
flowchart TD
    A["Change ready"] --> B["Deterministic and evidence checks"]
    B -->|fail| A
    B -->|pass| C["Independent review of exact version"]
    C -->|blocking findings| A
    C -->|ready| D{"Critical or protected area?"}
    D -->|yes| E["Owner explicitly approves"]
    D -->|no| F["Authorized decision"]
    E --> F
    F --> G["Apply exact approved version"]
```

## What each check is for

| Check | Sees | Does not see |
|---|---|---|
| Deterministic tests | Specified behavior, format, completeness | Missing cases or unencoded rules |
| Evidence checks | Source, provenance, verifiable claims | Claims with inaccessible underlying records |
| Independent review | Logic, gaps, weak claims, inconsistencies | Everything, with certainty |
| Owner or authorized decision maker | Whether this should happen at all | Fine detail at volume |

These align with the [three verification layers](staged-workflow.md#three-verification-layers). A clean-context model review may help challenge assumptions; it is not an assurance audit or a substitute for authorized human approval.

## What the reviewer receives

- The specification and the success test.
- The exact change and version identifier.
- The test and evidence-check results, including gaps.
- The relevant policy and acceptance criteria, not an account of why the author believes the change is right.

## Severity and next step

| Finding | Response |
|---|---|
| Critical | Block acceptance: serious privacy, safety, authority or integrity risk. Fix and recheck |
| Major | Block acceptance: material requirement or evidence failure. Fix and recheck |
| Minor | Fix or explicitly defer if acceptance criteria remain satisfied; record the rationale |
| Improvement | Optional enhancement; record it for a later version |

A fix creates a new version. Review and approval must refer to the exact version proposed for acceptance, even for small edits.

## Example (fictional)

A reviewer discovers that a small wording change altered the expected behavior of a test. It is a Major finding if a material requirement is no longer checked. The lesson is to recheck the actual version rather than exempting a change because it seems small.

## How to adopt it

1. Separate the author from the reviewer.
2. Require a review record that identifies the version and findings.
3. Make the merge or acceptance control refuse an approval that refers to an older version.
4. List protected areas and name the authorized decision maker.
5. Keep review reports. Use the [review report template](../06-templates/review-report.md).

## Cost and business value

Independent review consumes time and effort. Group related work when appropriate, while preserving clear acceptance criteria and accountability. The goal is to ensure what is accepted is exactly what was examined. Technical enforcement and testing are required; a reviewer can still miss defects.

See also [change control](../03-governance/change-control.md).
