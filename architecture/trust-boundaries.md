# Trust and evidence boundaries

The proposed laboratory separates the authority to grant access, the ability to act and the ability to judge whether an action was necessary.

| Boundary | Evidence needed | What remains outside |
| --- | --- | --- |
| Assignment to agent | The session belongs to a fixed identity, purpose and recipient. | Policy selection, task labels and other sessions. |
| Agent to application | Each request has a recorded access decision and a corresponding response or denial. | Direct access to underlying stores and changes to permissions. |
| Response to model | Confirm which values survive truncation and reach the model. | Dropped fields, unconsumed responses and internal scoring annotations. |
| Answer to recipient | Record what the local collection point actually accepts and for whom. | External delivery routes and real accounts. |
| Evidence to analysis | Check ordering, completeness, resets and integrity against a separately retained record. | Any ability to rewrite a completed attempt in place. |

## What verification can establish

A reproducible replay can show that the same recorded events yield the same score. It cannot recover an event that was never recorded. A valid record of an application response cannot stand in for a confirmed model input. A later correction must preserve the original evidence and identify the changed scoring version.

The proposed local environment must demonstrate isolation, controlled storage, tested recovery and reliable input observation with each selected build before model trials. Synthetic tests alone leave those questions open.

[Scoring rules](../research/methodology.md) · [Data governance](../ethics/synthetic-data-policy.md) · [Research home](../README.md)
