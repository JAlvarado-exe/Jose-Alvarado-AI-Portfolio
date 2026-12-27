# José Alvarado | AI implementation & workflow automation

**Technical program delivery · Process improvement · Agentic AI governance**

I help teams turn AI-assisted work into outcomes they can measure, verify, and safely adopt. My approach combines industrial engineering, project management, and AI implementation: start with the operational problem, design the controls, and measure the result.

Industrial engineer · Master's in Project Management · Lean Six Sigma Green Belt · English C1 · 7+ years of overall professional experience across regulated operations, process improvement, and project delivery.

**21+ hours/week recovered · 7 recurring workflows redesigned · 4 departments collaborating**  
*Reported career outcomes across nine months of AI and automation work; not independently audited.*

Earlier operations and project delivery: **22 projects transitioned to global execution teams · 45% reduction in complaint closure/reporting time.** These are separate career outcomes, not results of the seven AI-enabled workflows.

**[View the portfolio website](https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/)** · [One-page executive brief](https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/one-pager.html)

[Executive brief](00-start-here/executive-brief.md) · [Technical brief](00-start-here/technical-brief.md) · [GitHub profile](https://github.com/JAlvarado-exe)

![Make AI useful. Make it verifiable. Define success criteria, verify the work, then make an evidence-based decision.](assets/portfolio-hero.svg)

## Explore the portfolio

Choose a reading path:

- **Hiring / leadership:** [executive brief](00-start-here/executive-brief.md) → [professional process-improvement case](05-projects/ai-enabled-process-improvement.md). Start with outcomes, ownership, and adoption.
- **Technical interview:** [technical brief](00-start-here/technical-brief.md) → [Skills Orchestrator](05-projects/skills-orchestrator.md) → [Role Exam Harness](05-projects/role-exam-harness.md). Inspect design decisions and tests.
- **Practitioner:** [methodology](02-methodology/README.md) → [governance](03-governance/README.md) → [reusable templates](06-templates/README.md). Adapt a controlled workflow.

## Business impact

**Can AI improve a real workflow, rather than simply generate more output?**

![7 recurring processes redesigned, 21+ hours recovered per week, four departments involved. Career outcomes reported by the author.](assets/portfolio-impact.svg)

I redesign recurring workflows with AI and automation, coordinate implementation across functions, and support users through adoption.

[Read the business-process improvement case →](05-projects/ai-enabled-process-improvement.md) for scope, measurement limits, and the general approach.

## Public reproducible projects

### Skills Orchestrator: help agents find the right instructions

When an instruction library grows, agents can miss a relevant procedure or retrieve distracting material. I designed an offline Python tool that retrieves relevant guidance or abstains when it lacks confidence.

![Frozen synthetic regression: 30/30 expected top-three matches and 10/10 correct abstentions. Exploratory expected hits remained 7/14; correct silence improved from 2/4 to 4/4.](assets/portfolio-validation.svg)

**Public synthetic evidence:** the frozen regression suite maintained **30/30 expected top-three matches** and **10/10 expected abstentions** from candidate commit `13ecb2f` to v0.3.0 (not the earlier v0.1.2 baseline). Exploratory expected hits stayed at **7/14**; correct silence improved from **2/4 to 4/4**. The remaining misses are visible.

[Explore the project](05-projects/skills-orchestrator.md) · [Run the example](https://github.com/JAlvarado-exe/skills-orchestrator#try-a-real-workflow) · [Validation report](https://github.com/JAlvarado-exe/skills-orchestrator/blob/main/docs/VALIDATION.md)

### Role Exam Harness: test the evaluator

Can an examiner detect unsafe decisions instead of rewarding them? This offline Python harness checks fictional refund recommendations against explicit authority, a written key, and deliberate scoring failures.

**Public synthetic evidence:** 30 authored regression cases; 20/20 design and 10/10 reserved exact reference decisions; 22/22 disallowed approve-all recommendations detected; 9/9 selected scorer mutations detected. Always-hold and always-deny failed despite zero serious faults. These are scripted controls, not LLM results, an independent holdout, or production reliability.

[Explore the test design](05-projects/role-exam-harness.md) · [Run the project](https://github.com/JAlvarado-exe/role-exam-harness) · [Recorded results](https://github.com/JAlvarado-exe/role-exam-harness/blob/4a0e76a61a0dca2b7b9f0d21d770891dccb8fe3a/reports/exam.md)

## How I design agent work

### Agent governance & evaluation

How do you know a model's confident answer is something a business should act on?

In my independent AI projects, I use process controls to make agent work inspectable: define success before execution, move deterministic checks into code, verify evidence, review independently, reserve consequential decisions for an authorized person, and turn failures into tests.

![Conceptual control flow: specify, execute, verify, independently review and decide; revise when review identifies a gap.](assets/portfolio-controls.svg)

- **[Workflow methodology](02-methodology/README.md):** specifications, model routing, verification and escalation.
- **[Governance](03-governance/README.md):** authority, confidentiality and evidence.
- **[Evaluation](04-evaluation/README.md):** role-specific exams, simulated cases and validation of the tests themselves.
- **[Evidence-gated research](05-projects/evidence-gated-research.md):** an internal workflow-control observation with an open corrective-action loop.

## Evidence, authorship & boundaries

AI agents contribute substantially to the code and text of my independent projects. I define the problem, specify acceptance criteria, direct implementation, and decide what I accept. See the [responsibility and verification model](00-start-here/technical-brief.md#responsibility-and-authority).

Four evidence labels separate career outcomes, runnable synthetic tests, internal observations, and fictional demonstrations. They must not be combined into a claim of production accuracy, verified financial ROI, or commercial deployment.

[Evidence guide](03-governance/evidence-and-honesty.md) · [Project library](05-projects/README.md) · [Metrics and limitations](07-metrics/README.md) · [Glossary](00-start-here/glossary.md)

---

**Let's discuss an AI implementation worth measuring.**

[Connect through my GitHub profile](https://github.com/JAlvarado-exe)
