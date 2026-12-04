# CT-002: Guidance for unknown claim IDs
Owner: @naveedahmedsiddiqui (product owner)
Status: draft — proposed for product review in the intent PR; not yet approved.

## Problem
When a customer enters a well-formed claim ID that does not exist (for example CLM-9999), ClaimTrack responds "Claim not found. Try CLM-1001 to CLM-1004." That text lists demo IDs, but it does not tell the customer what probably went wrong or what to do next. Customers who mistype an ID may assume their claim is missing and contact support.

## Desired outcome
For an unknown but well-formed claim ID, the customer sees a clear message telling them to check the claim ID and try again. The page shows it in the existing accessible live region, replacing any earlier result.

## Affected users and systems
- Customers using the claim-status page (apps/claimtrack-web).
- The claims API unknown-ID response (services/claims_api), which supplies the error text the page displays.
- Automated tests that cover the unknown-ID case.

## Scope and exclusions
In scope:
- The error text returned for an unknown, well-formed claim ID, and how the page shows it.
- Tests proving the new text and the unchanged status code.

Out of scope:
- The HTTP status code, which stays 404.
- Malformed IDs, which keep their current 400 response and message.
- The four supported claim states and their next steps.
- The success response shape and schema (packages/claims_contract).
- Authentication, real customer data and production hosting decisions.

## Constraints
- An unknown claim must still return HTTP 404 with a JSON `error` field.
- Malformed IDs still return 400. CLM-1001 to CLM-1004 behave exactly as today.
- Plain language consistent with the brand skill. Never reveal whether any other claim exists or belongs to someone.
- Render untrusted values with textContent. Synthetic data only. Python standard library only, with no runtime dependencies.
- Existing exact-response checks must keep passing, or be updated only for the changed message text.

## Success measures
- GET /api/claims/CLM-9999 returns 404, and its `error` text tells the user to check the claim ID and try again.
- On the page, submitting CLM-9999 shows that guidance and clears any previous status.
- python3 scripts/test.py and python3 scripts/check.py pass, with a test that asserts both the 404 and the guidance text.
- CLM-1001 still returns 200 `received`, and a malformed ID still returns 400.

## Open questions
- Should the message keep naming the demo IDs (CLM-1001 to CLM-1004)? They help this synthetic demo, but a customer-facing product should not list other IDs. Product decision is needed in the spec.
- Exact final wording is to be agreed in the spec, for example: "We couldn't find that claim. Check the claim ID and try again."
