# CT-003: APR interest calculator on the portal
Owner: @naveedahmedsiddiqui (product owner)
Status: draft. Proposed for product review in the intent PR; not yet approved.

## Problem
The ClaimTrack portal only shows claim status. The requester wants customers to be able to work out the interest on an amount from an APR, without leaving the portal.

## Desired outcome
The portal page has a calculator with three controls:
- a **Total amount** field
- an **APR** (annual percentage rate) field
- a **Calculate** button

Pressing Calculate shows the interest on the total amount at that APR in an accessible result area. Invalid input gets a clear error instead of a result.

## Affected users and systems
- Customers using the portal page (apps/claimtrack-web).
- Possibly the claims API (services/claims_api), if the calculation is done on the server rather than in the page. The spec decides.
- Automated tests for the calculation and input validation.

## Scope and exclusions
In scope:
- The total amount and APR inputs, the Calculate button, the result display and input validation.
- Tests for the calculation, rounding and invalid input.

Out of scope:
- The claim-status lookup, which is unchanged, as are its API responses and contract.
- Linking the calculation to any claim, payment or stored record.
- Storing or tracking calculations or users' inputs.
- Real customer data, authentication and production hosting decisions.

## Constraints
- The existing claim-status form, its results and accessibility must not change.
- Render values with textContent. Synthetic data only. Python standard library only, with no runtime dependencies.
- Plain language consistent with the brand skill.

## Success measures
- Entering a total amount and an APR and pressing Calculate shows the interest, using the formula and rounding agreed in the spec.
- Empty, negative or non-numeric input shows an error and no result.
- python3 scripts/test.py and python3 scripts/check.py pass, with tests for the calculation and validation.
- The claim-status lookup behaves exactly as today.

## Open questions
- **Ethics policy conflict (owner ruling needed).** The ethics skill lists calculating or displaying interest from an APR as prohibited (riba, item 1). As written, this intent is expected to fail the ethics-reviewer gate. The owner must choose one:
  1. keep it and record a ruling for this item;
  2. change it to a permitted alternative, such as a fixed, disclosed fee or an instalment splitter with no time-based charge;
  3. withdraw it.
- **Product need.** How does an interest calculator help someone checking a claim? Is it tied to claims, for example late-settlement interest, or a standalone tool?
- **Calculation definition.** Over what period: one year, or a user-entered term? Simple or compound interest? Rounding, currency, and minimum and maximum values?
- **Calculation location.** In the page only, or through a new API endpoint?
