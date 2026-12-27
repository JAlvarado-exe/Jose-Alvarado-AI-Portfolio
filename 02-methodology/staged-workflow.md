# Staged workflow

**Evidence: general method.**

## The problem

A vague task can invite expensive iterations and a confident but unverified result. A staged workflow makes success, routing and stop conditions explicit.

## Method

1. Define the success test before execution.
2. Classify the task: retrieval, extraction, implementation, design or judgment.
3. Select the simplest adequate method. Use code for deterministic calculations and rules.
4. Specify inputs, outputs, boundaries, acceptance criteria and an effort limit.
5. Execute and verify the result in three layers according to the task's risk.
6. Obtain the applicable authorized decision on the exact result.
7. Record findings; revise or stop under the stated conditions.

```mermaid
flowchart TD
 A[Define success] --> B[Specify scope]
 B --> C[Route by capability and risk]
 C --> D[Execute]
 D --> E[1. Deterministic checks]
 E --> F[2. Evidence and claim checks]
 F --> G[3. Independent review]
 G --> H{Verification satisfied?}
 H -->|No| I[Classify cause; correct or stop]
 I --> B
 H -->|Yes| J[Authorized decision]
 J --> K[Record evidence and lessons]
```

## Three verification layers

| Layer | Purpose | Examples |
|---|---|---|
| 1. Deterministic checks | Test what can be specified in code | Tests, schema validation, calculations, file and link checks |
| 2. Evidence and claim checks | Establish whether a claim is supported by the available evidence | Check provenance, reproduce a metric, open a cited source, mark gaps |
| 3. Independent review | Challenge assumptions, identify missed cases and review against the specification | A reviewer who did not author the result examines the exact candidate and verification record |

These are three distinct lenses, not a claim that every task needs three separate agents. Cheap or low-risk work may use a proportionate review; any omitted layer and its rationale should be recorded when evidence is used to support consequential decisions. Independent review does not grant authority. Acceptance or escalation comes after verification and follows the [authority rules](../03-governance/authority-levels.md).

If a material check fails, do not advance to acceptance. Fix and reverify the exact changed version, or stop with the issue documented.

## Failure and escalation

| Cause | Meaning | Response |
|---|---|---|
| Specification | Required behavior is unclear | Improve acceptance criteria |
| Environment | A tool, dependency or permission is unavailable | Resolve the environment or report the limitation |
| Capability | The method cannot satisfy a clear requirement | Evaluate a better method |
| Evidence | The check cannot support the claim | Improve the test and reassess |

A larger model is not the default remedy for all failures. Bound retries; when more work is unlikely to improve the outcome, stop or ask the decision owner.

## How to use it

Select one recurring task. Define a baseline, acceptance test, elapsed time, effort and failure categories. Compare changes within consistent conditions and report the limitations.

Start with the [task specification](../06-templates/task-specification.md).

[Methodology index](README.md)
