# Lesson

Turns a failure into a fix and a test, so the same failure cannot return unnoticed.
A lesson without a check is only a reminder.

## Blank

```markdown
# Lesson <number>: <short name>
Date:
## What happened
## Impact
## Cause
## Fix
## Test or control that now guards it
## What it does not cover
```

## Example (invented)

```markdown
# Lesson 3: report written before the check ran
Date: 2027-01-12
## What happened
An agent reported success; the tests had not run.
## Impact
One wasted review.
## Cause
The report did not require command output.
## Fix
Reports must include the command and its result.
## Test or control that now guards it
A script rejects a report without them.
## What it does not cover
A command that runs and tests the wrong thing.
```
