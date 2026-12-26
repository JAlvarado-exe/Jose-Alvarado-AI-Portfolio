# Decision record

One page per decision that someone will question later.
It keeps the options and the reason, so the debate is not repeated.

## Blank

```markdown
# <number>. <decision title>
Date: <date>   Status: proposed | accepted | replaced by <number>
## Context
## Options
| Option | For | Against |
|---|---|---|
## Decision
## Consequences
## What would change our mind
```

## Example (invented)

```markdown
# 7. Keep agreed discounts in a register
Date: 2027-01-10   Status: accepted
## Context
The assistant must remember terms agreed weeks earlier.
## Options
| Option | For | Against |
|---|---|---|
| Larger model | No new code | Higher cost, memory still limited |
| Register in code | Exact and testable | Must be maintained |
## Decision
Register in code.
## Consequences
Every new term must be recorded before it applies.
## What would change our mind
Faults that the register cannot prevent.
```
