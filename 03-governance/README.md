# Governance

Which decisions can an agent make, and when must a person intervene? Governance sets the authority, data and evidence boundaries.

These are general methods that a company can adopt. They say who decides, not how any particular product enforces it.

## Four questions

| Question | Page |
|---|---|
| What may an agent do without asking? | [authority-levels.md](authority-levels.md) |
| Which data may go to which model? | [data-and-confidentiality.md](data-and-confidentiality.md) |
| How does a change get approved? | [change-control.md](change-control.md) |
| What may be claimed as true? | [evidence-and-honesty.md](evidence-and-honesty.md) |

## How they connect

```mermaid
flowchart TD
    A["Data class"] --> B["Which models may see it"]
    C["Authority level"] --> D["Who must approve"]
    B --> E["Work"]
    D --> E
    E --> F["Change control"]
    F --> G["Evidence record"]
```

## Principles

| Principle | Meaning |
|---|---|
| Least authority | An agent gets only what the task needs |
| Reversibility | The harder to undo, the higher the approval |
| Independence | The author does not approve the work |
| Exactness | Approval refers to one version |
| Honesty | Unknown stays unknown |

## Roles

| Role | Responsibility |
|---|---|
| Owner | Critical decisions; accountable for the result |
| Orchestrator | Splits work, sets limits, checks evidence |
| Executor | Does the task within the specification |
| Reviewer | Examines work it did not write and recommends the next step; cannot grant critical-action authority |

## Start small

1. Write the four authority levels for one team.
2. Classify the data that team handles.
3. Require review of the exact version.
4. Label every claim as measured, estimated or unknown.

## Related pages

- [Methodology](../02-methodology/README.md)
- [Templates](../06-templates/README.md)

## Operational implications

Leaders need to know what an AI system can do on its own and who answers for it. These four pages give a plain starting policy.
