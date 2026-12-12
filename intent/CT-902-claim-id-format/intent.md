# CT-902: State the claim ID format in the hint under the field
Owner: @naveedahmedsiddiqui (product owner)
Status: draft, proposed for product review in the intent PR; not yet approved.

## Problem
The claim ID field accepts only CLM- followed by four digits. When a customer submits anything else, for example "1001", the browser stops the form and shows its built-in message, such as "Please match the requested format." That message never says what the format is. The only clue is the line of demo IDs under the field.

This can be reproduced on the current page by entering 1001 and pressing Check status. There is no usage data, because ClaimTrack is a synthetic demo.

## Desired outcome
The hint under the field states the expected format in plain words. It is always visible, so the customer can read it before typing and after the browser rejects an entry, and can correct the entry, which stays in the field.

## Affected users and systems
- Customers using the claim-status page (apps/claimtrack-web).
- No other system. The claims API and the claim records are not involved.

## Scope and exclusions
In scope:
- One short format description added to the existing visible hint: "CLM- followed by four digits".
- A test that the served page contains it.

Out of scope:
- The browser's own validation message, which differs between browsers.
- The accepted format, the claims API and its messages, the four claim states, page layout, and any new script or storage.

## Constraints
- This changes the existing page. No new software, service or dependency is needed.
- Follow the brand and security skills. Use fixed text only, with no user input in it.
- Accessibility: the field keeps its label, its keyboard submission and its link to the hint through aria-describedby.
- Synthetic data only. No personal data is collected or stored.

## Success measures
- The visible hint contains "CLM- followed by four digits" and still lists the demo IDs. An automated test proves both are in the served page.
- After 1001 is rejected, the hint is still visible and the entry is still in the field. This is a manual check in one desktop browser and one phone browser.
- CLM-1001 to CLM-1004 and CLM-9999 behave exactly as before, shown by the existing tests.
- python3 scripts/test.py and python3 scripts/check.py pass.

## Open questions
- None.
