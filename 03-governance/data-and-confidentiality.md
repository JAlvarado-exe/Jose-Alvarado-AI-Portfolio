# Data and confidentiality

Classify data before choosing where it may be processed or published; the permitted route depends on its confidentiality.

## Four classes

| Class | Examples | May go to |
|---|---|---|
| A. Public or synthetic | Published material, invented companies | Approved models, subject to applicable terms |
| B. Internal | Plans, code, non-personal working notes | Providers approved by the owner |
| C. Confidential or personal | Customer, employee or contract data | Only approved services with suitable terms, minimum necessary; local processing where possible |
| D. Secrets | Passwords, keys, tokens | No model |

If the class is not known, treat it as the more restricted one.

```mermaid
flowchart TD
    A["Data to use"] --> B{"Secret?"}
    B -->|yes| X["Never send to a model"]
    B -->|no| C{"Personal or confidential?"}
    C -->|yes| Y["Approved service, minimum needed"]
    C -->|no| D{"Public or synthetic?"}
    D -->|yes| Z["Approved models"]
    D -->|no| W["Approved providers"]
```

## Working rules

- Test and examine with synthetic data.
- Send the smallest extract that does the job.
- Keep secrets out of repositories, logs and state files.
- Check a provider's data terms before first use, and note the date.
- Treat output built from restricted data as restricted.

## Privacy filter before publishing

Publishing is a critical action. See [authority levels](authority-levels.md).

| Step | Who |
|---|---|
| Write with a list of forbidden topics | Author |
| Run an automatic check | Script |
| Read as a stranger, a competitor and a hiring manager | Reviewer |
| Approve publication | Owner |

## Automated and manual review

Scan proposed public material for secret patterns, private identifiers, links and accidental disclosure, then review the actual files in context. A clean automated result is not proof that no sensitive material remains. Check the publication surface separately, including metadata and file history.

## How to adopt it

1. Write your four classes with three real examples each.
2. Name the approved providers per class.
3. Add a secret scan and a term check before publishing.
4. State who decides in doubtful cases.

This page is a working method and not legal advice. Regulated data needs review by the people responsible for compliance.

## Operational implications

One wrong paste can expose customers or contracts. A short, shared rule prevents most doubtful choices before they happen.
