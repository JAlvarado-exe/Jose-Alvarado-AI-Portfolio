# Staged workflow

## The problem

A vague task can invite expensive iterations and a confident but unverified result. A staged workflow makes success, routing and stop conditions explicit.

## Method

1. Define the success test before execution.
2. Classify the task: retrieval, extraction, implementation, design or judgment.
3. Select the simplest adequate method. Use code for deterministic calculations and rules.
4. Specify inputs, outputs, boundaries, acceptance criteria and an effort limit.
5. Execute and run deterministic checks.
6. Review the exact output independently when useful; escalate consequential decisions.
7. Record findings; revise or stop under the stated conditions.

```mermaid
flowchart TD
 A[Define success] --> B[Specify scope]
 B --> C[Route by capability and risk]
 C --> D[Execute]
 D --> E{Checks pass?}
 E -->|No| F[Classify cause]
 F --> B
 E -->|Yes| G[Independent review]
 G -->|Findings| F
 G -->|Accept| H[Authorized decision]
 H --> I[Record evidence and lessons]
```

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
