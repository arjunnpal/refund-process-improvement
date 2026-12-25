# Process maps (assumed)
## Current
```mermaid
flowchart LR
A[Customer requests refund] --> B[Ticket joins single queue] --> C[Agent checks order] --> D{Valid?}
D -->|Yes| E[Refund issued]
D -->|No| F[Rejected with reason]
```
## Proposed
```mermaid
flowchart LR
A[Customer requests refund] --> B{Up to Rs 200 and under 3 past refunds?}
B -->|Yes| E[Auto refund]
B -->|No| C[Agent review] --> D{Valid?}
D -->|Yes| G[Refund issued]
D -->|No| F[Rejected with reason]
```
## Gap analysis
| Area | Current | Desired | Action |
|---|---|---|---|
| Triage | One queue | Split by risk | Rules engine |
| Speed | Manual for all | Instant for low risk | Auto-approval |
| Updates | Customer follows up | Proactive status | Notifications |

## Root cause of slow refunds (hypotheses to validate)
No risk-based triage, all decisions manual, and payment issues depend on a second team.
