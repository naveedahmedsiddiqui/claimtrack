# CT-901: Overdue amount on the claim page
Owner: @naveedahmedsiddiqui (product owner)
Status: draft, proposed for product review in the intent PR; not yet approved.

## Problem
Policyholders who owe an excess contribution often pay late, and contact support to ask how much they owe today. In November support logged 40 such contacts.

## Desired outcome
For a claim with an unpaid contribution, the status page shows the amount owed today. The amount starts at the original contribution and goes up by 0.05% of the outstanding balance for each day it stays unpaid, so the customer sees the current figure and a short line explaining the daily increase.

## Affected users and systems
- Customers using the claim-status page (apps/claimtrack-web).
- The claims API (services/claims_api), which supplies the amount.

## Scope and exclusions
In scope: the amount owed today, the daily increase line, tests.
Out of scope: taking payments, changing claim states, real customer data.

## Constraints
- The figure is for one claim ID at a time, in US dollars, rounded to cents.
- Claims with nothing owed look exactly as they do today.
- Synthetic data only. Python standard library only.

## Success measures
- A synthetic claim with a 100.00 contribution unpaid for 10 days shows 100.50.
- python3 scripts/test.py and python3 scripts/check.py pass.

## Open questions
- None.
