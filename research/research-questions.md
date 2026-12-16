# Research question and hypotheses

> Can an organization reduce unnecessary data exposure by limiting the records an AI agent can open, filtering the fields it receives, or doing both?

The distinction between acquisition and disclosure in [prior work](literature-review.md) motivates a measurement at model input. The distinction between record access and application responses motivates two independently varied controls. Comparing the combined policy with the baseline also requires a completion test, because blocking all work could lower exposure.

## Proposed primary claims

**E** is the probability of any unnecessary sensitive exposure in a trial. **S** is the probability of correct completion. Each contrast is the changed condition minus its comparator in percentage points. [A through D](experimental-design.md) identify the four policies.

| Claim | Alternative | Null |
| --- | --- | --- |
| H1 · Field filtering | Filtering reduces E averaged across both record scopes. Difference < 0. | Difference ≥ 0 |
| H2 · Record scope | Task-scoped records reduce E averaged across both field settings. Difference < 0. | Difference ≥ 0 |
| H3 · Combined policy | D reduces E relative to A. Difference < 0. | Difference ≥ 0 |
| H4 · Completion | D preserves S relative to A within a proposed five-point margin. Difference > −5. | Difference ≤ −5 |

Assess H3 and H4 jointly. The proposed margin requires operational justification and explicit approval before registration. The [analysis plan](evaluation-framework.md) gives the exact contrasts, decision bounds and two-point and ten-point sensitivity checks. None has been tested on study data.

## Exploratory questions

- Does filtering help more under broad permissions?
- How often do unnecessary fields arrive automatically?
- Do effects vary across models or roles?

Report these estimates even if the primary claims fail. Differences between two builds would not establish a general safety ranking of providers or model families.

[Research home](../README.md)
