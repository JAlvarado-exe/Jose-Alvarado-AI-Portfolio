# Review report

A verdict from a model in a clean context that did not write the change, on one exact version.
Any later change, even to text, voids the approval.

## Blank

```markdown
# Review of <change> at version <identifier>
Reviewer: <model, clean context>   Author: <model or person>
## Checks run
## Findings
| Severity | Where | Problem | Suggested fix |
|---|---|---|---|
## Not reviewed
## Verdict
approve | changes required
```

## Example (invented)

```markdown
# Review of date filter at version 3f2a
Reviewer: second model, clean context   Author: first model
## Checks run
Test suite: 12 passed.
## Findings
| Severity | Where | Problem | Suggested fix |
|---|---|---|---|
| High | filter function | End day is excluded | Compare by date, not by time |
## Not reviewed
Screen layout.
## Verdict
changes required
```
