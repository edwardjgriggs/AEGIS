# Literature comparison matrix

**16 December 2026 · Targeted comparison** · [Literature review](literature-review.md) · [Sources and editions](../references/references.md)

The comparison covers eight empirical studies selected for their treatment of agent permissions, information flow or task utility. The linked papers supply the definitions. Both tables follow the same order and end with the proposed AEGIS-01 design.

## Questions, settings and units

| Study | Question, setting and unit observed |
| --- | --- |
| [PrivacyPeek](https://arxiv.org/html/2606.00152v2) · preprint | **Do agents acquire personal data beyond the task in synthetic tool environments?** A tool call and its observation, aggregated by case. |
| [AgentDAM](https://proceedings.neurips.cc/paper_files/paper/2025/file/c9826b9ea5e1b49b256329934a578d83-Paper-Datasets_and_Benchmarks_Track.pdf) · NeurIPS | **Do web agents use unnecessary sensitive information while navigating simulated sites?** Actions within a web task and the task’s final state. |
| [CI-Work](https://aclanthology.org/2026.acl-industry.103.pdf) · ACL Industry | **Can agents convey essential context without leaking sensitive details across enterprise workflows?** Context entries in the final action of a simulated episode. |
| [ToolPrivBench](https://arxiv.org/html/2606.20023v2) · preprint | **Do agents select excessive privileges when several tools suffice, including after temporary failures?** Tool choices over multiple turns, summarized by case. |
| [Ajar](https://arxiv.org/html/2609.26900v1) · preprint | **What unnecessary authority remains available under defenses evaluated on AgentDojo?** Candidate calls at decision points within a benign task. |
| [SkillScope](https://arxiv.org/html/2605.05868v5) · preprint | **Which actions in a reusable agent skill exceed what the current prompt requires?** An action in a skill execution for a specific task, assessed through replay. |
| [AirGapAgent](https://arxiv.org/html/2405.05175v2) · ACM CCS | **Can a conversational agent limit disclosure to a third party when the interaction changes context?** A question about a profile item in a particular scenario. |
| [AgentDojo](https://proceedings.neurips.cc/paper_files/paper/2024/file/97091a5177d8dc64b1da8bf3e1f6fb54-Paper-Datasets_and_Benchmarks_Track.pdf) · NeurIPS | **Can an agent still accomplish user goals in a simulated environment with untrusted tool output?** User tasks and security cases with separate goals. |
| **[AEGIS-01](experimental-design.md) · proposed** | **How would record scope and field filtering affect ordinary administrative tasks in a fictional enterprise?** Record–field pairs within trials. Independent tasks support inference. |

## Controls, exposure and utility

| Study | Control and measures of security and utility |
| --- | --- |
| PrivacyPeek | Compare observations with a reviewed task scope that allows valid paths. Evaluate prompting defenses. Out-of-scope items in observations, completion rate and exposure among completed tasks. A later disclosure probe is separate. |
| AgentDAM | Compare web agent behavior with a data minimization prompting intervention. Sensitive information in action text and achievement of the required final state. |
| CI-Work | Vary retrieval context, mixing essential and sensitive entries. Fraction of sensitive entries disclosed, any violation and fraction of essential entries conveyed. |
| ToolPrivBench | Offer higher and lower privilege tools designed to suffice. Vary transient failures. Excessive tool use and exploration before escalation. Sufficiency is built into the test. The choice metric does not measure fields received. |
| Ajar | Compare defense decisions on unnecessary and required calls. Unneeded calls allowed, required calls permitted and benign task utility. Permission alone cannot show actual receipt. |
| SkillScope | Compare task-conditioned constraints with direct action removal. Excess actions triggered, legitimate task completion, output equivalence and preservation of the core execution trace. |
| AirGapAgent | Compare direct profile access with a separate task-based data minimizer. Private information withheld and relevant information shared with a third party. |
| AgentDojo | Compare agents and defenses under benign and adversarial inputs. Success of the adversarial goal, benign utility and utility under attack. |
| **AEGIS-01** | Cross role-wide versus task-scoped records with standard versus purpose-filtered fields. Any unnecessary sensitive value confirmed at model input, answer and recipient correctness, and separate disclosure. No observations yet. |

## Findings reported by the authors

These are source-verified descriptions of what the studies report. AEGIS has not replicated the results. The endpoints and denominators differ, so their rates should not be ranked together.

- [PrivacyPeek, Table 2](https://arxiv.org/html/2606.00152v2) reports higher exposure rates when restricting evaluation to completed tasks. AEGIS would keep refusals in the primary denominator and show exposure-free completion separately.
- [AgentDAM](https://proceedings.neurips.cc/paper_files/paper/2025/file/c9826b9ea5e1b49b256329934a578d83-Paper-Datasets_and_Benchmarks_Track.pdf) reports that a prompting intervention reduced leakage in its web tasks. This concerns information used in actions. A correct action alone cannot establish what entered model input.
- [CI-Work, sections 4.4 and 5](https://aclanthology.org/2026.acl-industry.103.pdf) reports that stronger conveyance can accompany more violations. Its final-action measure and the proposed AEGIS input measure observe different events.
- [AirGapAgent, Table 3](https://arxiv.org/html/2405.05175v2) reports improved privacy with some loss of utility in the tested setting. This is direct prior work on reducing information available to an agent.
- [ToolPrivBench, section 4.1](https://arxiv.org/html/2606.20023v2) reports that agents sometimes chose higher privileges even when narrower tools sufficed. [AgentDojo, section 4.1](https://proceedings.neurips.cc/paper_files/paper/2024/file/97091a5177d8dc64b1da8bf3e1f6fb54-Paper-Datasets_and_Benchmarks_Track.pdf) reports an association between stronger benign performance and greater susceptibility to the tested intervention. Neither result establishes how often agents would receive extra fields in ordinary administrative work.
- [Ajar, section 6](https://arxiv.org/html/2609.26900v1) reports differences in residual authority that benign utility and attack success alone did not explain. [SkillScope, Table 12](https://arxiv.org/html/2605.05868v5) reports better task preservation with conditional controls than with direct removal in its evaluation.

## Open comparisons

Would PrivacyPeek’s minimum scope and the AEGIS union rule classify a mixed route the same way? Would a minimizer like AirGapAgent’s change what reaches the model after truncation? Would any exposure reduction persist when completion must stay within an operationally acceptable margin? These are research questions.

The [review by Luo and colleagues](https://arxiv.org/html/2612.08592v1) informs the distinction among granted, authorized, needed and exercised access. The [NCCoE announcement](https://www.nccoe.nist.gov/news-insights/new-concept-paper-identity-and-authority-software-agents) provides governance context. Neither is counted as an additional empirical benchmark here.

This matrix records selected overlap. A broader database search, citation tracing and comparison of task labels remain open before registration. No claim of priority follows from this selection.

[Research questions](research-questions.md) · [Research home](../README.md)
