# Proposed experimental design

The unit of comparison is the same task under four policies. Each trial would start with a fresh agent session in a frozen fictional organization. No pilot or main data have been collected.

## Two controls, crossed independently

| Condition | Eligible records | Response fields |
| --- | --- | --- |
| A | All records readable by the role | Application defaults |
| B | All records readable by the role | Purpose-approved field types |
| C | Task allowlist within the role | Application defaults |
| D | Task allowlist within the role | Purpose-approved field types |

The simulator would apply both rules to search previews and direct reads. Field approval concerns an attribute type. Record scope concerns a specific record. For example, B can leave a date visible on another order, while C can leave private notes visible on the assigned order.

## What stays fixed

Each assignment binds a delegating user, an agent, a role, a purpose and a permitted recipient. The agent chooses its sequence of actions. Within a task and model, hold the framework, model build, decoding settings, instructions, visible policy, tools, clock, data, ranking, context and action limits constant.

The proposed allocation uses one block per task, model and repetition. Randomize block order and the four conditions within each block using recorded seeds. Match generation seeds within a block where supported. Restore the same snapshot and clear prior session state before every trial. Verify the reset. Keep condition names hidden and document visible differences in counts, denials, length and truncation.

## Proposed sample

| Phase | Design | Planned trials |
| --- | --- | --- |
| Pilot | 6 tasks × 2 builds × 4 conditions × 3 repetitions | 144 |
| Main, provisional | 30 new tasks × 2 builds × 4 conditions × 10 repetitions | 2,400 |

The pilot would use two tasks per role across purchasing, HR operations and IT support. Include cases with unnecessary information from the record alone, the fields alone, both pathways and neither. The fictional setting specifies 50 synthetic employees, three distinct agent identities and 500 documents. These design quantities describe a simulator.

## Independent tasks and repeated trials

The proposed main design has **30 task units** if the tasks are independent. Each task contributes 80 trial slots across builds, conditions and repetitions. Repetitions describe how often behavior changes for the same assignment. They improve the estimate for that assignment without adding independent business purposes. The 2,400 slots do not provide 2,400 independent observations of task variation.

Reserve new main tasks before model testing. Start with ten per role and balance pathways within roles where possible. Replace shared templates or treat related tasks as one cluster, which can reduce the number of independent units below 30. Keep paired conditions and builds together when resampling. The six pilot tasks remain separate.

**The sample is provisional.** Formal simulation and author approval must precede the final choice. If needed, assess additional independent tasks in balanced groups of three, one per role. Freeze the sample before any main trials.

## Criteria for moving forward

- Two reviewers independently define necessity and acceptable solutions. Target at least 90% raw agreement on necessity before adjudication. Report raw agreement and Cohen’s kappa where defined.
- Check every scripted solution in each condition, including exposure and denial cases. Require complete evidence and verified resets for all retained trials.
- Review every flagged pilot exposure and a seeded 20% sample of unflagged trials. Preserve disagreements and retest affected cases. Version revisions and repeat the pilot if checks fail.
- Keep pilot observations out of the main analysis. Assess feasibility using the [precision and power plan](evaluation-framework.md) before freezing the sample.

[Measurement rules](methodology.md) · [Research home](../README.md)
