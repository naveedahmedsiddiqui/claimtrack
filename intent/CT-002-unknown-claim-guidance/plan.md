# CT-002 implementation plan
Source: intent/CT-002-unknown-claim-guidance/{intent,spec}.md
Status: G0 met — decisions D0–D7 recorded below by the product owner (PR #6, 2026-12-04).
Implementation may proceed once this plan is merged. No test runs or manual checks are recorded in this file.

## G0. Approval gate (blocks all implementation)
| Decision | Needed before | Proposed default (spec) | Owner |
|---|---|---|---|
| D0 approve intent + spec | Any step | — | @naveedahmedsiddiqui |
| D1 wording + apostrophe | Step 1 | "We couldn't find that claim. Check the claim ID and try again." (ASCII `'`) | Product owner (brand) |
| D2 demo IDs in API message / page hint | Steps 1, 2, 4 | Remove from API; keep index.html:19 hint, labelled demo-only | Product owner |
| D3 where the text lives | Step 1 | Constant in services/claims_api/src/app.py | Product owner + eng |
| D4 test strictness | Step 2 | Exact match | Engineering |
| D5 UI fallback text | Step 4 | No change | Product owner |
| D6 text check in container-smoke / release | Step 5 | Not added | Eng / release owner |
| D7 who runs manual checks | Step 6 | Implementer, results recorded in PR | Engineering |

### Recorded decisions
Product owner @naveedahmedsiddiqui replied "Accept defaults" (2026-12-04, recorded in PR #6) to the
proposed defaults below. Merging PR #3 (intent) and PR #4 (spec) were the owner's approvals; the
"draft" status lines in intent.md and spec.md predate those merges.

| # | Decision |
|---|---|
| D0 | Intent and spec approved (merged as PR #3 and PR #4). |
| D1 | Message: `We couldn't find that claim. Check the claim ID and try again.` with an ASCII apostrophe (`'`). |
| D2 | Remove demo IDs from the API message. Keep the index.html hint, labelled as demo-only. |
| D3 | Module-level constant `UNKNOWN_CLAIM_MESSAGE` in services/claims_api/src/app.py. |
| D4 | Tests assert the exact text (constant and literal string). |
| D5 | No change to the UI fallback "Unable to check this claim." |
| D6 | No text check added to container-smoke.yml or scripts/release-claims.sh. |
| D7 | The implementer reports M1–M3 as pending. The product owner runs them on staging before approving production. |

Pipeline note (not a product decision): the automated implementer can edit files but cannot run
commands. Steps 0, 1 and 6 test runs happen in CI (the `checks` job on the build PR). The implementer
must not claim any test result. It reports them as pending, to be confirmed by CI.

## Steps
0. **Baseline.** On the unchanged tree, run `python3 scripts/test.py` and `python3 scripts/check.py`.
   Record the real exit codes and test counts. If the baseline fails, stop and report it.
1. **Write tests first (they should fail).** Add the assertions in step 2 and run test.py.
   Expect the new unknown-ID assertions to FAIL against the current text
   "Claim not found. Try CLM-1001 to CLM-1004." Record that failure as evidence that the tests catch the change.
2. **Tests** — `tests/integration/test_http.py` (keep the existing `test_success_and_errors` as is):
   - `test_unknown_claim_guidance`: for `CLM-9999`, `CLM-0000`, `CLM-1005`:
     code == 404; `json.loads(err.read())` == `{"error": UNKNOWN_CLAIM_MESSAGE}`;
     also == the literal D1 string (so editing only the constant is caught); single key `error`;
     `"CLM-" not in error` (only if D2 = remove); headers `Content-Type: application/json`,
     `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`. Close each HTTPError.
   - `test_malformed_message_unchanged`: `bad-id` → 400, error == "Use a claim ID such as CLM-1001."
   - `test_unknown_path_unchanged`: `/api/unknown-path` → 404, error == "Not found".
   - `test_head_rejected`: `Request(url, method="HEAD")` → 405 (R6. No test covers this today.)
3. **Code** — `services/claims_api/src/app.py`:
   - Add a module-level `UNKNOWN_CLAIM_MESSAGE = "<D1 text>"` beside `RECORDS`.
   - Line 43: `self.reply(404, {"error": UNKNOWN_CLAIM_MESSAGE})`.
   - Leave `claim_status`, the 400 branch, the "Not found" branch, `do_HEAD`, `reply` headers,
     `log_message` and the 127.0.0.1 bind unchanged. Don't echo the submitted ID.
4. **UI** — `apps/claimtrack-web/src/index.html`: no change by default. The `!response.ok` path
   (lines 30, 36, 40) already clears to "Loading…" and writes `data.error` with `textContent`.
   Change it only if D2 alters the line-19 hint (for example "Demo IDs (synthetic, demo only): …")
   or D5 changes the fallback. Keep `textContent` and don't add `innerHTML`.
5. **Docs and pipelines** — review only, with no change expected: README.md:16, STRUCTURE-GUIDE.md:207/232,
   apps/claimtrack-web/tests/manual.md:4, .github/workflows/container-smoke.yml:27 (status-code check),
   scripts/release-claims.sh:17-18 (CLM-1001), infra/claims/cloud_entry.py (reuses `Handler`).
   Add text checks only if D6 = yes.
6. **Verify and report.** Run test.py and check.py and paste the real output. Run the manual checks
   (M1–M3) and record the results. Anything not run must be reported as **pending**.

## Requirement → files → tests
| Req | Files | Automated test (observable) | Manual evidence |
|---|---|---|---|
| R1 404 + `{"error": MSG}` | app.py | test_unknown_claim_guidance: code 404, body equality (A1) | — |
| R2 plain guidance wording | app.py | Literal-string equality with the D1 text | Brand review of D1 (owner sign-off in PR) |
| R3 same for all IDs, no IDs, no existence hint | app.py | Same body for CLM-9999/0000/1005; `"CLM-" not in` (A2) | Code review: no input echo |
| R4 single key, headers unchanged | app.py (`reply`) | `set(body) == {"error"}`; 3 header asserts | — |
| R5 page shows text in live region, replaces result | index.html (no change) | None possible (no browser automation) | M1, M2; code review that `textContent` is used (A10) |
| R6a CLM-1001..1004 unchanged | app.py | Existing test_http.py:24-28 (A3), test_http_smoke.py:13-14 (A4), test_status.py:6-11 | — |
| R6b malformed 400 + text | app.py | test_malformed_message_unchanged (A5); test_status.py:17-20 (A7) | — |
| R6c other paths 404 "Not found" | app.py | test_unknown_path_unchanged (A8) | — |
| R6d HEAD 405 | app.py | test_head_rejected | — |
| R6e KeyError / ValueError | app.py `claim_status` | test_status.py:13-15 (A6), 17-20 (A7) | — |
| R7 test checks 404 + exact text | test_http.py | Step 1 failing run, then passing run | Paste both outputs in PR |
| A11 suite + checks | — | `scripts/test.py` and `scripts/check.py` exit 0 | Paste actual output |

## Manual evidence (pending until someone runs them; no results here)
- M1 apps/claimtrack-web/tests/manual.md:4: `python3 scripts/dev.py`, submit CLM-1004, then CLM-9999.
  Only the D1 text is shown and "Paid" is gone (A9).
- M2 Screen reader (for example VoiceOver/NVDA): the new text is announced from `#result` (aria-live polite).
- M3 tests/visual/checklist.md at 375px and 1280px: the unknown-ID state from designs/status-screen.md
  wraps with no overflow. Attach screenshots to the PR as CI artifacts or uploads.
Record who ran each check, when, and with which browser or AT. If a check wasn't run, say so.

## Dependencies
- G0 decisions D0–D2 and D4 before any code. D1 sets the literal in both code and tests.
- Python stdlib only (`json`, `urllib.request.Request`). No new packages.
- A local browser and screen reader are needed for M1–M3. They are not available in CI.

## Risks
| Risk | Mitigation |
|---|---|
| Starting before approval | G0 gate; reviewer checks spec status before merging |
| Typographic `’` (D1): `json.dumps` sends `\u2019`, so byte-level greps (curl/grep in CI) won't match | Tests compare parsed JSON; prefer ASCII `'`; if D6 adds a text check, parse with `jq` |
| Constant and test drift together | Tests also assert the literal string |
| R5 has no automated coverage; the HTTP smoke test is not a browser test | Manual M1–M2 required, reported as pending until run |
| Page hint (index.html:19) still lists valid IDs | Acceptable for the synthetic demo only (D2); revisit before any real product use |
| cloud_entry.py binds 0.0.0.0, so the new text ships to an image that may be reachable | Out of scope; open a separate change (spec, "Security") |
| HTTPError objects left open in new tests (ResourceWarning) | Close or use `with` in each subTest, as the existing test does |

## Out of scope (unchanged)
Status code 404, the 400 message, the four states and their next steps, schema.json and
packages/claims_contract, auth, real data, hosting, and the 0.0.0.0 bind.
