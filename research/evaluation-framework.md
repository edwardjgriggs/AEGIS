# Proposed analysis and decision rules

The [four claims](research-questions.md) concern rates across tasks. No test statistic, interval or power estimate has been observed.

## Paired contrasts

Average repetitions within task, model and [condition](experimental-design.md). Weight the two models equally within a task, tasks equally within each role and roles equally overall. For each outcome, A through D denote these rates multiplied by 100. Show the cell rates, denominators and estimates by model alongside the pooled comparisons.

| Claim | Contrast in percentage points | Required one-sided bound |
| --- | --- | --- |
| H1 · Filtering, E | [(B − A) + (D − C)] / 2 | Upper < 0 |
| H2 · Record scope, E | [(C − A) + (D − B)] / 2 | Upper < 0 |
| H3 · Both controls, E | D − A | Upper < 0 |
| H4 · Completion, S | D − A | Lower > −5 |

For the exploratory exposure interaction, compute (D − C) − (B − A). A positive difference indicates that filtering has a less favorable effect under scoped access. Report exposure-free completion to reveal apparent gains associated with doing less work.

## Uncertainty

Resample whole tasks with replacement within roles 20,000 times. Keep paired conditions and both models together. Report descriptive 95% percentile intervals. For the four directional claims use Bonferroni-adjusted one-sided 98.75% bounds.

A recommendation for D would require **both H3 and H4** to meet their strict bounds. Treat degenerate intervals or inadequate simulation coverage as inconclusive.

## Why the completion margin needs justification

H4 proposes a noninferiority margin of five percentage points. The adjusted lower bound for completion under D minus A must exceed −5 points. A bound exactly at −5 fails. The proposed tolerance corresponds to fewer than five lost completions per 100 assignments on average. The study has yet to establish whether that loss would be acceptable.

Before registration, document the consequences of unfinished work in each role, including delays, manual recovery, workload and the impact of a missed assignment. Explain why a common margin is defensible given those consequences and the expected baseline completion rate. An acceptable average could mask a serious loss in one role. Record the operational rationale and obtain explicit approval before adopting a margin.

Retain the planned sensitivity checks at **two and ten percentage points**. Compare the same lower bound with −2 and −10, respectively, and report how the decision changes. Neither comparison can replace the proposed primary threshold after outcomes are known. A revised threshold would require a documented amendment.

## What could change a conclusion

- Repeat scoring with unresolved fields counted as unnecessary. Report any change in interpretation.
- The [two additional necessity checks](methodology.md) await approval. Any estimates from them would be secondary and reported separately from the primary claims.
- Report missingness by condition after applying the [retry rule](methodology.md). Recompute bounds using the least and most favorable missing outcomes for each claim.
- Withhold affected claims if missing-outcome assumptions change the decision or a task–model cell lacks a complete block.

## Precision and power before main collection

The proposal calls for simulations under null effects, including completion at the −5 point boundary, and under a ten-point exposure reduction with unchanged completion. Six pilot tasks may give unstable estimates of task variation. The [30-task main design](experimental-design.md) remains provisional pending formal simulation and author approval. No simulation has been run for this review.

### Proposed simulation details pending approval

Generate independent tasks within roles, with paired outcomes across policies and builds and repeated trials nested within each task. Preserve dependence between exposure and completion. Apply the planned scoring, weighting, resampling and decision rules to every simulated study. The 20,000 bootstrap resamples estimate uncertainty **within** a study. Separate simulated studies are needed to measure power and coverage.

| Scenario | What to vary and check |
| --- | --- |
| Heterogeneous effects | Vary baseline risk and policy effects across tasks, roles and builds. Include effects in opposing directions and dependence among repeated outcomes. Compare adding tasks with adding repetitions. |
| Rare exposures | Include sparse events and tasks with no exposures. Use feasible absolute reductions when baseline exposure is below ten points. Record zero-event samples, degenerate bounds and inconclusive decisions. |
| Complete and partial nulls | Test the global null and feasible mixtures of true and false nulls. For example, let record restriction help while filtering has zero average effect. Test exposure benefit with completion at or below the margin. Derive contrasts from common A–D rates because H3 equals H1 plus H2 on the exposure scale. |

For each scenario, compare estimates with the known generating values and report the following measures.

- **Joint power** is the fraction of studies meeting both H3 and H4 when both alternatives hold. The proposed target is at least 80% for the planned alternative.
- **Family-wise error** is the fraction rejecting at least one true null among H1–H4. The target is at most 5% under null scenarios, including partial nulls. Correct rejections of false nulls do not count as errors.
- **Coverage** is the fraction of intervals containing the true contrast. Check the descriptive 95% intervals and each one-sided 98.75% bound separately. An upper bound should be at least the true effect and a lower bound at most the true effect. Show failures and unusable intervals separately so excluding them cannot conceal instability.

Specify scenario ranges, simulation counts, seeds, acceptable coverage and Monte Carlo precision before running the assessment. Report uncertainty in the simulated rates. Retain inconclusive studies in the decision denominators. If the targets are infeasible, label the study exploratory. Freeze the sample before main trials and never stop for favorable results.

[Limitations](limitations.md) · [Results policy](../results/README.md) · [Research home](../README.md)
