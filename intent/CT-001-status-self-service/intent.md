# CT-001: Claim status self-service
Status: illustrative accepted record; not an actual organizational approval.
Owner: product-owner@example.invalid
## Problem
Customers contact support to ask whether a claim has progressed.
## Outcome
A customer can see a claim's current state and next step.
## Scope
One local demo page and a read-only endpoint; four synthetic claim records.
## Constraints
No customer PII. No runtime dependencies. Loopback access only.
## Success
All four supported states display the correct next step; unknown IDs show a useful error.
## Open questions
Production authentication, claim ownership, retention, and hosting remain undecided.
