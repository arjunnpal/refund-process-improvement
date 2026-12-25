# Food Delivery Refund Process Improvement
A Business Analyst case study on **QuickBite**, a fictional food delivery company.
**All data is simulated** and the current process is assumed. Results show the method, not real business performance.

## Problem
Every refund is reviewed manually, so simple cases wait in the same queue as risky ones.

## Findings (2,000 simulated tickets)
| Finding | Result |
|---|---|
| Top reasons | Late delivery 37.1%, missing item 30.1% |
| Slowest reason | Payment issue, 40.1 hours on average |
| Repeat contact | 34.9% when over 24h, 9.3% otherwise |
| Low-risk tickets (up to ₹200, under 3 refunds in 90 days) | 48.9%, of which 90.5% were approved |

The simulation was built with more repeat contact for slow tickets and fewer approvals for frequent claimers, so those patterns are by design.

## Recommendation
Pilot automatic approval for low-risk tickets and keep manual review for the rest.
- **Time:** 978 tickets x 8 minutes (assumed) = about 130 agent hours per 2,000 tickets.
- **Trade-off:** about 9.5% of these (roughly 93) would previously have been rejected, costing at most about ₹18,600.
- **Pilot:** 10% of eligible tickets for 4 weeks, compared with a manual control group.
- **Measure:** resolution time, repeat contact rate, refund cost and abuse rate.

## Contents
- [Business requirements](docs/BRD.md)
- [Process maps and gap analysis](docs/process.md)
- [User stories](docs/user_stories.md)
- [SQL queries](sql/analysis.sql)

## Run it
`python run_analysis.py` (Python 3, no extra packages)
