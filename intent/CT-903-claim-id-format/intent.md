# CT-903: Say the claim ID format when the browser rejects an entry
Owner: @naveedahmedsiddiqui (product owner)
Status: draft, proposed for product review in the intent PR; not yet approved.

## Problem
The claim ID field accepts only CLM- followed by four digits. When a customer submits anything else, for example "1001", the browser stops the form and shows its built-in message, such as "Please match the requested format." That message never says what the format is. The only clue is the line of demo IDs under the field.

This can be reproduced on the current page by entering 1001 and pressing Check status. There is no usage data, because ClaimTrack is a synthetic demo.

## Desired outcome
The browser's message also states the expected format in plain words, so the customer can correct the entry without help.

## Affected users and systems
- Customers using the claim-status page (apps/claimtrack-web).
- No other system. The claims API and the claim records are not involved.

## Scope and exclusions
In scope:
- One short format description on the existing claim ID field, using the standard HTML title attribute that browsers add to their validation message.
- The same description added to the visible hint under the field, so it doesn't depend on the title attribute for touch and screen-reader users.
- A test that the served page contains both.

Out of scope:
- The accepted format, the claims API and its messages, the four claim states, page layout, and any new script or storage.

## Constraints
- This changes the existing page. No new software, service or dependency is needed.
- Follow the brand and security skills. Use fixed text only, with no user input in it.
- Accessibility: the field keeps its label, its keyboard submission and its link to the hint through aria-describedby.
- Synthetic data only. No personal data is collected or stored.

## Success measures
- Entering 1001 and pressing Check status shows a browser message that contains "CLM- followed by four digits". This is a manual check, done in one current desktop browser and one current mobile browser.
- The visible hint contains the same words, and an automated test proves both are in the served page.
- CLM-1001 to CLM-1004 and CLM-9999 behave exactly as before, shown by the existing tests.
- python3 scripts/test.py and python3 scripts/check.py pass.

## Open questions
- None.
