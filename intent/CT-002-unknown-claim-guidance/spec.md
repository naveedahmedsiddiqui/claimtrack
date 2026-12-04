I couldn't create the file because I only have read access in this session. Below is the proposed spec. It is meant to go in `intent/CT-002-unknown-claim-guidance/spec.md`.

I checked the research against `intent.md`, `templates/spec.md`, the CT-001 spec and `services/claims_api/src/app.py`, and they match. The intent is still a draft, so this spec is also a draft. Neither has been approved.

---

```markdown
# CT-002 requirements and design
Source intent: intent/CT-002-unknown-claim-guidance/intent.md (Status: draft — not yet approved)
Status: draft — proposed for product review. Not approved. Implementation must not start
until the intent and this spec are approved by the product owner (@naveedahmedsiddiqui).

## Requirements and acceptance examples

R1. For a well-formed but unknown claim ID (matches `CLM-[0-9]{4}`, not in `RECORDS`),
    `GET /api/claims/<id>` returns HTTP 404 with JSON body `{"error": UNKNOWN_CLAIM_MESSAGE}`.
R2. UNKNOWN_CLAIM_MESSAGE tells the customer to check the claim ID and try again, in plain
    language. Proposed wording (decision D1):
    "We couldn't find that claim. Check the claim ID and try again."
R3. UNKNOWN_CLAIM_MESSAGE is the same for every unknown ID. It does not include the submitted
    ID or any other claim ID. It does not say whether any claim exists or who it belongs to
    (subject to D2).
R4. The 404 body has exactly one key, `error`. The response headers stay as they are:
    `Content-Type: application/json`, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`.
R5. When the customer submits an unknown ID on the page, R2's text appears in the existing
    `<output id="result" aria-live="polite">`, set with `textContent`, and replaces any earlier result.
R6. Nothing else changes:
    - CLM-1001..CLM-1004 return 200 with exactly `{id, status, next_step}` and today's values.
    - Malformed IDs return 400 `{"error": "Use a claim ID such as CLM-1001."}`.
    - Paths that are neither the API nor the page return 404 `{"error": "Not found"}`.
    - HEAD returns 405.
    - `claim_status()` still raises `KeyError` for unknown IDs and `ValueError` for malformed ones.
R7. An automated test checks both the 404 status and the exact guidance text (see D4).

### Acceptance cases

| # | Input | Expected | Verified by |
|---|-------|----------|-------------|
| A1 | GET /api/claims/CLM-9999 | 404; body == {"error": UNKNOWN_CLAIM_MESSAGE} | new assertion in tests/integration/test_http.py |
| A2 | GET /api/claims/CLM-0000 and CLM-1005 | Same body as A1; body does not contain "CLM-" (if D2 = remove) | integration test |
| A3 | GET /api/claims/CLM-1001 | 200; keys == {id, status, next_step}; status == "received" | existing test_http.py check (unchanged) |
| A4 | GET /api/claims/CLM-1004 | 200; status == "paid" | existing tests/e2e/test_http_smoke.py (unchanged) |
| A5 | GET /api/claims/bad-id | 400; error == "Use a claim ID such as CLM-1001." | existing status-code check; add a text assertion to guard against regression |
| A6 | claim_status("CLM-9999") | raises KeyError | existing test_status.py:13-15 (unchanged) |
| A7 | Traversal, `<script>`, Arabic-Indic digits, lowercase | raise ValueError / 400 | existing test_status.py:17-20 (unchanged) |
| A8 | GET /api/unknown-path | 404; error == "Not found" | new regression assertion (recommended) |
| A9 | Page: submit CLM-1004, then CLM-9999 | Result region shows only R2's text; "paid" is gone; screen reader announces it | MANUAL: apps/claimtrack-web/tests/manual.md:4, tests/visual/checklist.md |
| A10 | Page: unknown-ID text rendered | Shown via textContent; no HTML is interpreted | Code review of index.html (no change expected) |
| A11 | python3 scripts/test.py, python3 scripts/check.py | Both exit 0 | Run by implementer; report actual output |

A9 has no automated browser test. It can only be confirmed by running the manual checklist,
and the implementer must report it as pending until that has been done.

## Design and contracts

- Text location: add a module-level constant `UNKNOWN_CLAIM_MESSAGE` in
  `services/claims_api/src/app.py`. The `except KeyError` branch (currently line 43) uses it.
  Tests import the constant **and** also compare against the literal string, so a change to the
  constant alone is caught. The contract package stays out of scope per the intent (see D3).
- Domain function: `claim_status` is unchanged. The message is chosen in the HTTP layer, so the
  `KeyError` contract and the tests that rely on it stay as they are.
- Error shape: `{"error": <string>}` as today. No new fields (no codes, no echoed ID).
  `packages/claims_contract/schema.json` still defines only the success shape.
- UI (`apps/claimtrack-web/src/index.html`): no code change is needed for R5. The existing
  `!response.ok` branch already writes `data.error` with `textContent` after clearing the result
  with 'Loading…'. A UI change is needed only if D2 removes the hint at line 19 or D5 changes the fallback.
- Deployment paths that will carry the new text with no extra change: `infra/claims/cloud_entry.py`
  (reuses `Handler`) and the Docker image used by `container-smoke.yml`.

### Compatibility

| Consumer | Depends on | Impact |
|----------|------------|--------|
| tests/integration/test_http.py | 404/400 codes, success keys | Passes as is; gains text assertions |
| services/claims_api/tests/test_status.py | KeyError / ValueError | Unchanged |
| tests/e2e/test_http_smoke.py | Page load, CLM-1004 "paid" | Unchanged |
| .github/workflows/container-smoke.yml | CLM-1001 received, CLM-9999 → 404 | Unchanged; optional text check (D6) |
| scripts/release-claims.sh | CLM-1001 | Unchanged; optional (D6) |
| scripts/check.py | Schema/STATUSES, success fields | Unchanged |
| index.html | `data.error` string | Unchanged contract |
| README.md:16, STRUCTURE-GUIDE.md:207,232 | Describe the 404 only | Review wording; no change expected |

No existing test checks the old text "Claim not found. Try CLM-1001 to CLM-1004.", so the
intent's rule "update exact-response checks only for the changed message text" means no
existing check needs updating.

## UX and error states

| State | Code | Message shown | Change |
|-------|------|---------------|--------|
| Found | 200 | Status label + next step | None |
| Unknown, well-formed | 404 | UNKNOWN_CLAIM_MESSAGE | **Changed** |
| Malformed | 400 | "Use a claim ID such as CLM-1001." | None |
| Network/JSON failure or missing `error` | — | "Unable to check this claim." | None (see D5) |

- Plain language, no dates or promises (brand skill). The proposed wording does not mention
  contacting support. Adding a support route would be a separate decision.
- The earlier result is cleared on submit (ux skill). This is already true and must stay so.
- `designs/status-screen.md` "unknown ID" state: re-inspect with the new text during A9.

## Security and policy concerns

- Leaking whether claims exist: today the message names valid IDs. R3 removes them from the API
  response. The static page hint (index.html:19) still lists CLM-1001..1004. That is acceptable
  only because this is a synthetic demo (D2).
- No echo: the submitted ID is never put in the error body. This avoids reflecting input and
  keeps the response the same for every unknown ID.
- Logging: still silenced (`log_message`). No new logging.
- Rendering: `textContent` only. No `innerHTML` is introduced.
- Data: synthetic records only. Standard library only. No new dependencies.
- Noted, out of scope: `infra/claims/cloud_entry.py` binds `0.0.0.0`, which conflicts with the
  security skill's loopback-only rule and with CT-001 R5. Leaking whether claims exist matters
  more if that image is reachable. This should be tracked as a separate change; CT-002 does not fix it.

## Unresolved decisions and owners

All of these need a decision from the product owner (@naveedahmedsiddiqui) unless noted. None has been made.

| # | Decision | Proposed default | Owner |
|---|----------|------------------|-------|
| D0 | Approve intent.md (currently draft) and this spec | — | Product owner |
| D1 | Exact wording, and straight (') vs typographic (’) apostrophe | "We couldn't find that claim. Check the claim ID and try again." with an ASCII apostrophe | Product owner (brand review) |
| D2 | Keep demo IDs in the API message? Keep the page hint at index.html:19? | Remove from the API message; keep the page hint as the demo aid, labelled as demo-only | Product owner |
| D3 | Where the text lives: app.py constant vs packages/claims_contract | app.py constant (contract is out of scope per intent) | Product owner + engineering |
| D4 | Test strictness: exact match vs key phrases | Exact match, because the wording is the requirement | Engineering |
| D5 | Should the UI fallback "Unable to check this claim." also give guidance? | No change (out of scope) | Product owner |
| D6 | Add a text check to container-smoke.yml / release-claims.sh? | Optional; status-code check is enough for release | Engineering / release owner |
| D7 | Who runs and records manual checks A9 (manual.md, visual checklist) | Implementer, results recorded in the PR | Engineering |
```

---

Notes:
- **Not run:** I haven't run `scripts/test.py`, `scripts/check.py` or the manual checks. A11 and A9 have no results yet.
- **Needs approval first:** implementation should wait until D0 is settled and the product owner has decided D1 and D2. D2 also decides whether the web page (`index.html`) needs any change at all.
