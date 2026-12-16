# The problem with judging only the answer

A team asks an agent to check one order. The team may routinely process payments as well as deliveries. Its permissions could be appropriate for the whole job yet unnecessarily broad for this assignment.

Three questions follow. Did the agent look up the wrong order? Did the application bundle a payment detail with a legitimate lookup? Did that detail ever reach the model? A transcript containing only the delivery date cannot settle any of them.

## Two decisions with different owners

| Decision | Example of a remaining problem |
| --- | --- |
| An identity administrator limits the set of records. | The right record can still carry an unnecessary field. |
| An application owner filters the types of fields returned. | An allowed field can still come from the wrong record. |
| Both apply their restrictions. | The task might become harder to finish. A refusal can look favorable if exposure is the only measure. |

These are hypothetical mechanisms. The study asks which policy changes the joint picture of access and useful work.

## Scope of the inquiry

AEGIS examines delegated authority, least privilege and accountability in enterprise AI. The connection to insider risk is the use of legitimate organizational access beyond an assignment's needs. AEGIS-01 uses benign tasks. It makes no inference about a person's intent, employee behavior or the frequency of insider incidents.

The [literature review](literature-review.md) explains why access, acquisition and delivery need separate evidence. The [research questions](research-questions.md) translate that distinction into comparisons.

[Research home](../README.md)
