# Change control

What you get here: how a change is approved, recorded and protected.

## Rules

1. A change is approved as an exact version.
2. Any later change voids the approval, including a text edit.
3. The author does not approve the change.
4. Checks run on a server, not only on the author's machine.
5. Protected areas need the owner in person.
6. Decisions of consequence get a record.
7. The change log is only appended.

```mermaid
flowchart LR
    A["Proposed change"] --> B["Checks"]
    B --> C["Independent review of version"]
    C --> D{"Edited after approval?"}
    D -->|yes| B
    D -->|no| E["Merge and log"]
```

## Protected areas

A protected area is a part where a mistake is costly or weakens the controls themselves. Typical examples:

| Area | Why |
|---|---|
| Security and permission settings | They guard everything else |
| Automated checks | Weakening a check hides later faults |
| Money and legal logic | Direct loss or liability |
| Data deletion or migration | May not be reversible |

## Records

| Record | Answers | Changes how |
|---|---|---|
| Decision record | What was decided, why and what else was considered | A new record replaces an old one |
| Change log | What changed and when | Appended |
| Review report | What was examined and found | Never edited after closing |

A decision record links an accepted change to the evidence, rationale, decision owner and version.

## A small case

For an illustrative small-change scenario, see [independent review](../02-methodology/independent-review.md).

## Urgent changes

Urgency is where controls are skipped. Keep the same steps and shorten the queue instead. If a step must be skipped, the owner decides, and the gap is written down and closed afterwards.

## How to adopt it

1. Turn on branch protection in your code tool.
2. Make approvals expire when the version changes.
3. List protected areas and owners.
4. Start decision records with the [template](../06-templates/decision-record.md).
5. Apply the same rules to documents and prompts, not only to code.

## Why it matters to a business

The goal is to ensure the approved version is the one accepted. Technical enforcement is required, and a retained record can support incident investigation.
