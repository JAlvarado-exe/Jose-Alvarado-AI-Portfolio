# Task specification

Gives an agent one job with a success test that a machine can run.
Writing it well lets a cheaper model do work that a long open session fails to finish.

## Blank

```markdown
# Task: <short name>
## Goal
<one sentence>
## Context to read
<only the files needed>
## Do
<numbered steps or decisions already taken>
## Do not
<out of scope, protected areas>
## Done when
<command or check, with the expected result>
## Limits
<time, attempts, model size>
## If blocked
<stop and report what, to whom>
```

## Example (invented)

```markdown
# Task: add a date filter to the order list
## Goal
Users can show orders between two dates.
## Context to read
The order list module and its tests.
## Do
1. Add optional start and end dates. 2. Include both end days.
## Do not
Change the database schema.
## Done when
The test suite passes, with new tests for empty, one-day and reversed ranges.
## Limits
Two attempts, mid-size model.
## If blocked
Stop and report the failing test.
```
