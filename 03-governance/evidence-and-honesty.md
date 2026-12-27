# Evidence and honesty

What makes a claim safe to use in a decision? Evidence must establish the exact behavior or result claimed.

## Claim against evidence

| Claim | Evidence |
|---|---|
| "The tests pass" | Output of a run on the exact version |
| "It is finished" | The success test, run by someone else |
| "The source says" | A citation that was opened and checked |
| "Quality is high" | A defined measure, with date and method |

A self-report, from a person or a model, is a claim.

## Rules

1. Unknown stays unknown. Do not fill a gap with a guess.
2. Every number has a date or period.
3. Every number says what it does not prove.
4. A self-score is an estimate and is never published as a measurement.
5. Failures are recorded with the same care as successes.
6. A withdrawn result is marked as withdrawn.

```mermaid
flowchart LR
    A["Claim"] --> B{"Can it be checked?"}
    B -->|no| U["Label as unknown or estimate"]
    B -->|yes| C["Check it independently"]
    C -->|holds| M["Publish with date and limit"]
    C -->|fails| F["Correct and record"]
```

## Evidence labels

Labels describe the source and what can be verified. They are categories, not a hierarchy or numerical score.

| Label | Meaning | Boundaries |
|---|---|---|
| Reported career outcomes | Anonymized professional experience reported by the author | No independent audit; granular employer records withheld |
| Public synthetic evidence | Runnable public artifacts and documented tests using invented or author-defined cases | Reproducible on stated conditions; not production accuracy |
| Internal observation | Aggregated, author-reported findings from independent operational work | Underlying records withheld; not independently reproducible |
| Fictional example or general method | A reusable design, explanatory example, or proposed evaluation | Not a claim of implementation or measured impact |

## Evidence in this portfolio

- [Skills Orchestrator](../05-projects/skills-orchestrator.md) provides public reproducible regression tests and exploratory limitations. Synthetic outcomes are not production accuracy.
- [Business process improvement](../05-projects/ai-enabled-process-improvement.md) describes author-reported career outcomes; private underlying records are not published.
- [Role Exam Harness](../05-projects/role-exam-harness.md) provides reproducible scripted controls, including 22/22 prohibited approve-all recommendations detected and 9/9 selected scorer mutations detected.
- [Evidence-gated research](../05-projects/evidence-gated-research.md) is an archived observation with follow-up impact unverified.

Most code and documentation in my independent projects are created with substantial AI assistance under my direction. Test counts, private prototype design and simulated evaluations do not establish production reliability.

## How to adopt it

1. Add three fields to status reports: evidence, date, limit.
2. Separate "measured", "estimated" and "unknown" in every report.
3. Sample and check citations from AI output.
4. Reward the report that says "I could not verify this".
5. Use the [review report template](../06-templates/review-report.md).

## Operational implications

Decisions are only as good as the claims under them. Marking what is known, guessed or unknown stops a confident summary from becoming an expensive mistake.
