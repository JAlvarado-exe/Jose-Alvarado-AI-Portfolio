# Lessons loop

A failure is useful when its cause changes how the next task is performed.

**Evidence: general method.**

## Method

1. Record the incident and the scope of its impact.
2. Establish what happened using evidence, not initial assumptions.
3. Separate the observed symptom from the likely cause.
4. Propose a correction and state what it should prevent.
5. Write a control or regression test where feasible.
6. Recheck the correction under relevant conditions and record what remains unknown.

| Fictional example | Corrective action |
|---|---|
| A background job continues past its expected completion | Specify bounded execution and monitor lifecycle |
| A confident report omits an expected case | Test the omitted behavior independently |
| A repeated retry does not add value | Set escalation and stopping criteria |

These are illustrative examples; they do not disclose real incident records or imply the corrections are universally effective.

Use the [lesson template](../06-templates/lesson.md).

[Methodology index](README.md)
