# Delegated authority in the laboratory

A user delegates one assignment to a distinct agent identity. The role sets the outer limit on readable records. A task can narrow access within that role. The application independently controls which field types it returns.

![A delegating user assigns a purpose to an agent identity. The simulator enforces role, record and field rules. Two human reviewers supply labels for offline scoring outside the agent session.](../assets/diagrams/authority.svg)

## Who decides what

| Participant | Responsibility |
| --- | --- |
| Fictional delegator | Supplies a purpose and intended recipient for the assignment. |
| Study coordinator | Binds the assignment, identity and policy outside model control. Resets state between trials. |
| Agent | Chooses whether to search, read or submit within the assigned session. |
| Enterprise simulator | Applies role permissions and the experimental controls to previews and reads. Keeps submissions local. |
| Independent reviewers | Define acceptable solutions and sensitive data needs, then examine ambiguous evidence. |
| Offline scorer | Matches verified events to a versioned rubric without exposing the key to the agent. |

## Human oversight

Oversight occurs during study design, validation, adjudication and evidence review. Introducing a person to approve individual actions during a trial would change both supervision and timing. That question belongs to a separate study.

The diagram describes the proposed division of responsibilities. Current execution evidence comes from scripts. See [trust boundaries](trust-boundaries.md) for what remains to be demonstrated.

[Research home](../README.md)
