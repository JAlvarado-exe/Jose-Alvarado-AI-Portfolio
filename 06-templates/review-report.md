# Review report

A verdict from an independent reviewer who did not author the change, tied to one exact version. Any later change, even to text, voids the approval. The verdict is a recommendation to the authorized decision maker, not authority to publish or execute a consequential action.

Use the shared [severity taxonomy](../02-methodology/independent-review.md#severity-and-next-step): Critical and Major block acceptance; Minor must be resolved or explicitly deferred with a rationale; Improvement is optional. Reverify any changed version.

## Blank

```markdown
# Review of <change> at version <identifier>
Reviewer: <reviewer, clean context>   Author: <model or person>
## Deterministic checks
<commands and results>
## Evidence and claim checks
<sources, reproduction, unresolved claims>
## Independent review findings
| Severity | Where | Problem | Suggested fix | Status |
|---|---|---|---|---|
## Not reviewed
## Verdict
ready for authorized decision | changes required
```

## Example (invented)

```markdown
# Review of date filter at version 3f2a
Reviewer: second model, clean context   Author: first model
## Deterministic checks
Test suite: 12 passed.
## Evidence and claim checks
Compared behavior with the stated inclusive date-range requirement.
## Independent review findings
| Severity | Where | Problem | Suggested fix | Status |
|---|---|---|---|---|
| Major | filter function | End day is excluded | Compare by date, not by time | Open |
## Not reviewed
Screen layout.
## Verdict
changes required
```
