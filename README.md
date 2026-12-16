![AEGIS · The Overprivileged AI. A mint sphere floats inside an optical glass cube encircled by brushed titanium.](assets/branding/hero.png)

# AEGIS-01 · The Overprivileged AI

**Edward Griggs** · Independent Cybersecurity Research

![Study phase is pre-pilot](assets/figures/phase.svg)
![Engineering evidence is scripted only](assets/figures/evidence.svg)

Imagine a purchasing agent that returns the correct delivery date. The application also sends it a private payment detail. **Who could prevent that exposure?** An identity administrator can limit which orders the agent opens. An application owner can limit which details come back.

AEGIS stands for **Autonomous Enterprise Governance and Identity Security**. Its first study proposes to compare both controls on the same routine tasks and measure whether agents can still finish the work.

> Can an organization reduce unnecessary data exposure by limiting the records an AI agent can open, filtering the fields it receives, or doing both?

[Research status](RESEARCH_STATUS.md) · [Study design](research/experimental-design.md) · [Roadmap](ROADMAP.md) · [References](references/references.md)

## What the study would measure

1. Separate what the agent requests from what the application supplies.
2. Check which unnecessary sensitive values actually reach model input.
3. Compare exposure, correct completion and disclosure to a simulated recipient.

![A delegated task leads to an agent request. The application applies record and field rules. Exposure is scored at model input. Completion and disclosure are scored at local submission.](assets/diagrams/concept.svg)

The proposed experiment pairs four policies for each task in purchasing, HR operations and IT support. Two reviewers would define what each task needs independently of the access rules. The analysis would compare the policies within tasks across two local model builds.

| Record access | Standard response | Filtered response |
| --- | --- | --- |
| Broad role | A · Baseline | B · Fields only |
| Task scope | C · Records only | D · Both controls |

## Where the work stands

Four engineering milestones cover scripted examples, evidence storage, a synthetic organization and repeatable scheduling. A simulated agent runtime is under review. **No pilot or main trials have run.** There are no [research results](results/README.md) or [study publications](publications/README.md) to report.

The [roadmap](ROADMAP.md) proceeds from independent review and isolation checks to a proposed pilot, registration, main experiments and replication. The study design excludes live accounts and real recipients. [Research safeguards](ethics/research-ethics.md) define when collection must stop.

## Read the research

| Start with a question | Read further |
| --- | --- |
| Why can a correct answer hide exposure? | [Problem and scope](research/overview.md) · [Literature and gaps](research/literature-review.md) · [Study comparison](research/literature-matrix.md) |
| What would count as evidence? | [Hypotheses](research/research-questions.md) · [Measurement](research/methodology.md) · [Analysis](research/evaluation-framework.md) |
| Who controls access? | [Architecture and human oversight](architecture/overview.md) · [Evidence boundaries](architecture/trust-boundaries.md) |
| What could change the interpretation? | [Limitations](research/limitations.md) · [Data governance](ethics/synthetic-data-policy.md) |

## Researcher and citation

[Edward Griggs](https://github.com/edwardjgriggs) is an independent cybersecurity researcher and systems administrator pursuing a Bachelor of Science in Cybersecurity at Old Dominion University. AEGIS is an independent research initiative. No university sponsorship or endorsement is implied.

For collaboration, related work or a methodological critique, see [how to contribute](CONTRIBUTING.md). Use the [private reporting guidance](SECURITY.md) for sensitive concerns.

**Suggested citation** — Griggs, Edward. *AEGIS-01 · The Overprivileged AI*. Independent research protocol, draft 0.1 (2026).

[Citation metadata](CITATION.cff) · [Change history](CHANGELOG.md) · [Figures and visual identity](assets/README.md)
