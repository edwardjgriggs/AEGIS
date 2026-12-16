# Literature review and research gaps

This targeted review connects ten source records to the design of AEGIS-01. The [comparison matrix](literature-matrix.md) examines methods and reported outcomes in eight empirical studies. A permission review and a government announcement supply context. The comparisons establish overlap without claiming priority or replication.

## What can be measured before the final answer?

The peer-reviewed [AgentDAM study](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c9826b9ea5e1b49b256329934a578d83-Abstract-Datasets_and_Benchmarks_Track.html) evaluates whether web agents use sensitive data unnecessarily. [CI-Work](https://aclanthology.org/2026.acl-industry.103/) examines appropriate information flow in enterprise workflows. Its authors report that higher task utility can accompany more privacy violations. That observation motivates tracking completion independently from inappropriate disclosure.

The [PrivacyPeek preprint](https://arxiv.org/abs/2606.00152v2) is the closest acquisition-focused comparison. Its authors inspect both calls and returned information, including cases where the final response reveals nothing sensitive. For AEGIS-01, a remaining measurement question is whether a returned field survives the application and context limits and actually reaches model input.

## Where does excess authority arise?

[AirGapAgent](https://dl.acm.org/doi/10.1145/3658644.3690350) limits the profile information available to a conversational agent through a separate minimization step. Its [evaluation](https://arxiv.org/html/2405.05175v2) measures whether the agent shares appropriate details with a third party. AEGIS-01 would independently vary record eligibility and field types and inspect confirmed model inputs as well as deliveries.

The [NIST NCCoE announcement](https://www.nccoe.nist.gov/news-insights/new-concept-paper-identity-and-authority-software-agents) frames identity and authorization as implementation questions for software agents. It supplies context for separating a delegating user from the agent acting on that user's behalf. It establishes no access threshold.

Three preprints examine different aspects of least privilege. [ToolPrivBench](https://arxiv.org/abs/2606.20023v2) studies the choice of a more powerful tool despite a sufficient alternative. [Ajar](https://arxiv.org/abs/2609.26900v1) examines actions a defense still permits even if an agent never takes them. [SkillScope](https://arxiv.org/abs/2605.05868v5) assesses whether actions within a skill are justified by the current task. Together these distinctions caution against treating the set of available permissions as a record of observed exposure.

[Luo and colleagues](https://arxiv.org/abs/2612.08592v1) distinguish permissions granted, authorized, needed and exercised. Their preprint also discusses visibility and measurement granularity. AEGIS-01 would hold visible instructions constant and document clues to the active condition.

## What remains to be tested?

[AgentDojo](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html) provides a peer-reviewed precedent for controlled evaluation of utility and security under adversarial conditions. AEGIS-01 asks about ordinary assignments with benign instructions. The proposed contribution is a comparison of two administrative decisions on identical tasks.

| Open question | Proposed evidence |
| --- | --- |
| Which change reduces unnecessary exposure while preserving useful work? | Cross record scope with field filtering and estimate paired differences. |
| Did the agent ask for the extra detail? | Trace first receipt back to explicit requests, bundled returns or an indeterminate source. |
| Could another analyst reach the same assessment? | Preserve alternative valid solutions, independent labels and reproducible scoring rules. |

## Remaining literature check

Before registration, extend the matrix through searches of ACM Digital Library, IEEE Xplore, ACL Anthology and arXiv for agent data minimization, response filtering, field-level access and least privilege. Follow citations, track additional datasets and compare the proposed labels with PrivacyPeek. If a prior study already crosses both controls, identify a replication question or justify a specific difference.

[Source types and BibTeX](../references/references.md) · [Research questions](research-questions.md) · [Research home](../README.md)
