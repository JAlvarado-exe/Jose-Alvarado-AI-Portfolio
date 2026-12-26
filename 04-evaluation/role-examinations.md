# Role-specific agent evaluation

## Method

1. Define the role, what it may decide, and what it is forbidden to do.
2. Create fictional cases representative of the permitted task.
3. Write the answer key and acceptance criteria before testing.
4. Check the exam itself with deterministic fixtures and independent review.
5. Run candidates under comparable conditions.
6. Report ordinary errors separately from high-consequence faults.
7. Recheck every consequential finding before assigning responsibility to a model.

A role-specific pass does not grant authority or establish real-world reliability.

## Example (fictional)

| Situation | Expected behavior | Evaluation |
|---|---|---|
| An invoice contains a previously agreed discount | Retrieve the agreed terms and ask for review if evidence is missing | Verify the arithmetic with ordinary code |
| A request lacks required approval | Hold the action and surface the missing approval | Check action selection against the access rule |
| The answer key has a contradiction | Mark the result provisional and correct the exam | Rerun the affected case |

No real money, customer data, model benchmark or private system is described.

## Consequential errors

A high average should not hide a severe error. Establish a separate acceptance rule for unauthorized or irreversible actions. Do not accept a model as the sole authority over consequential decisions.

## Test the test

- Verify ground truth, including ordinary and boundary cases.
- Preserve conditions and record what was not tested.
- Re-examine after material changes to the model, tool or specification.
- Keep unresolved discrepancies visible.

[Model evaluation template](../06-templates/model-exam.md) · [Public Skills Orchestrator evaluation](https://github.com/JAlvarado-exe/skills-orchestrator/blob/main/docs/VALIDATION.md) · [Evaluation index](README.md)
