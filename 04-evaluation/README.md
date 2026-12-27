# Evaluation

This section describes how to evaluate a model for a specific role and how to test whether the examination itself can support the intended conclusion.

## Why a model takes an exam first

A model that writes well can still move money or release information that should stay put. A vendor benchmark does not answer the question that matters here: what does this candidate do on the permitted tasks, under the applicable rules?

Treat a role like a position in a regulated process. Define the authority, the evidence required, and how consequential errors are handled before assigning responsibility.

| Without an exam | With an exam |
|---|---|
| The model is chosen by reputation or price | Candidates are evaluated against role-specific requirements |
| A serious error can go undetected | Fictional cases test specified classes of serious errors |
| "It seems good" | A count of valid and invalid results, faults, and their causes |
| Escalate everything to avoid mistakes | Both inappropriate approvals and unnecessary holds or rejections are counted |

## The path to a role

```mermaid
flowchart LR
  A["Define role and policy"] --> B["Design calibration cases and rules"]
  B --> L["Freeze candidate; reserve independent cases"]
  L --> C["Check exam integrity"]
  C -->|invalid| X["Withhold conclusion; fix exam"]
  C -->|valid| D["Run and audit candidates"]
  D --> E{"Any serious fault?"}
  E -->|Yes| F["Fail smoke-test criteria"]
  E -->|No| I{"Ordinary criteria met?"}
  I -->|No| F
  I -->|Yes| H["Meets tested criteria"]
  H --> J["Further evaluation; authorized decision"]
```

This illustrates a proposed evaluation process, not a documented completed model qualification. A small synthetic exam can rule out unsafe or ineffective behaviors on its own cases. Passing does not establish eligibility, operational reliability, or authority.

## Pages

| Page | What it covers |
|---|---|
| [Role examinations](role-examinations.md) | Proposed protocol: key independence, integrity, negative controls, and limits |
| [Role Exam Harness](../05-projects/role-exam-harness.md) | Runnable synthetic implementation of selected controls; not a completed model exam |
| [Model exam template](../06-templates/model-exam.md) | Predeclared criteria, run conditions, and report structure |

## Principles

1. **Integrity before scoring.** An invalid exam does not support a candidate conclusion.
2. **One serious fault fails the smoke-test criteria.** A high ordinary score cannot compensate for a serious fault. Zero observed serious faults alone does not establish success.
3. **Audit the key symmetrically.** Review passed and failed items under the same rules; have an independent human adjudicate disputes without access to the candidate's result.
4. **Test deterministic support narrowly.** Code can enforce defined rules. Compare what it does on matched cases, without inferring general model capability or savings.
5. **A result is tied to its conditions.** Freeze policy, cases, key, scorer, prompt, model and settings before running. Public or development-informed cases are regression evidence, not an unseen holdout.
6. **A self-report is a claim.** A model that says it finished is checked by another mechanism.

## Status

The role-examination method uses fictional situations and specifies proposed checks. No independent human key adjudication, blinded holdout, statistical qualification, or production performance is claimed by the illustrative method.

Related: [staged workflow](../02-methodology/staged-workflow.md), [evidence and honesty](../03-governance/evidence-and-honesty.md), [metrics](../07-metrics/README.md).

## Why it matters to a business

A company would not give signing authority to a new hire on the strength of a resume. Evaluation is one input to a bounded, accountable decision, not a substitute for that decision.
