# Business Requirements Document
**Objective:** Resolve low-risk refunds faster without a large rise in refund cost.

**Stakeholders:** Customers, Support agents, Support manager, Finance, Risk, Engineering.

**In scope:** Refund requests raised in the app. **Out of scope:** Restaurant penalties, payment gateway changes.

| ID | Functional requirement | Priority |
|---|---|---|
| FR1 | Customer selects an order and a refund reason | Must |
| FR2 | System auto-approves if amount is up to ₹200 and past refunds in 90 days are under 3 | Must |
| FR3 | All other requests go to an agent queue with order history | Must |
| FR4 | Customer is notified of each status change | Should |
| FR5 | Manager can change the thresholds or switch off auto-approval | Must |
| FR6 | Every decision is logged with the rule used | Must |

**Non-functional:** Automatic decision within 10 seconds; refund data visible only to authorised staff.

**Success targets (proposed):** Eligible tickets resolved in under 5 minutes; repeat contact below 12%; extra refund cost within the Finance-approved limit.

**Risks:** Abuse of auto-approval (monitor claim frequency); threshold too high (start with a pilot).
