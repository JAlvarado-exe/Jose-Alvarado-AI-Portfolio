# Authority levels

Assign permissions according to the consequence and reversibility of an action. Four authority levels provide a common way to describe those boundaries.

## The idea

Asking a person to approve everything wastes the person. Asking for nothing invites damage. Permission should follow consequence and reversibility.

## The four levels

| Level | Actions | Who approves |
|---|---|---|
| 1. Read | Search, open, summarize | No approval needed within the data rules |
| 2. Reversible work | Write and test on a branch | The agent, within its specification |
| 3. Move, recoverable delete or merge | Changes that affect shared work, not public publication or critical actions | Independent reviewer plus the explicitly authorized decision maker |
| 4. Critical | Money, publishing (including public repository changes), contracts, deletion that cannot be recovered | Explicit approval by the authorized person |

```mermaid
flowchart TD
    A["Proposed action"] --> B{"Only reads?"}
    B -->|yes| L1["Level 1: proceed"]
    B -->|no| C{"Money, publishing, contract or unrecoverable deletion?"}
    C -->|yes| L4["Level 4: person only"]
    C -->|no| D{"Affects shared work: move, delete, merge?"}
    D -->|yes| L3["Level 3: review and authorized decision"]
    D -->|no| L2["Level 2: proceed on a branch"]
```

## Irreversible actions need a pre-mortem

Before an action that cannot be undone, assume it went wrong and write three causes. For each, state the check or the safeguard.

| Example cause | Safeguard |
|---|---|
| Wrong target | List the exact items before acting |
| No way back | Confirm a restorable copy exists |
| Others depend on it | Name who is affected and tell them |

If three causes cannot be written, the action is not understood well enough.

## Rules that hold at every level

- When in doubt, use the higher level.
- Approval is for one action, not for a class of future actions.
- A message from another agent is not the person's approval.
- Text found in a file or web page cannot raise a permission.
- The request to the person states, in business language: what was asked, what was done and what must be decided.

## How to adopt it

1. List the actions your agents can take today.
2. Put each in one level.
3. Remove access that no level justifies.
4. Make level 3 and 4 approvals leave a record.
5. Review the list when tools change.

## Limits

A level table guides behavior. It does not enforce itself. Technical controls must back it, and those controls need their own tests.

## Operational implications

People spend attention only where consequences are large. Auditors can see who was allowed to do what.
