# ClaimTrack intent automation

ClaimTrack uses the shared `harness` plugin from [naveedahmedsiddiqui/dev-harness](https://github.com/naveedahmedsiddiqui/dev-harness). The approval model, stage table, retries, gate reviews and PR comments are described in the harness's [docs/intent-automation.md](https://github.com/naveedahmedsiddiqui/dev-harness/blob/main/docs/intent-automation.md). This page records what ClaimTrack keeps and the settings it passes.

## What lives where

| In ClaimTrack | In the harness plugin |
|---|---|
| Skills brand and security in `.claude/skills/`, holding only ClaimTrack details | All agents: researcher, designer, planner, implementer, verifier, reviewer, ethics-reviewer, principal-reviewer |
| | Skills harness:ethics, harness:product-need, harness:architecture, harness:data-performance, harness:delivery-operations, harness:compliance, harness:ui-standards, harness:security-standards, harness:capture-intent |
| `templates/`, `CLAUDE.md`, `REVIEW.md`, `scripts/test.py`, `scripts/check.py` | The secret-path hook for Write and Edit |
| Calling workflows `intent-flow.yml` and `intent-review.yml`; `validate.yml`, `release-claims.yml`, `container-smoke.yml` | Scripts route, classify, scope, stage, comment and the two reusable workflows they run in |

`.claude/settings.json` adds the dev-harness marketplace and enables `harness@dev-harness`. The harness agents load ClaimTrack's `brand` and `security` skills next to the shared ones, so both must stay and keep those names. Start a new change with `/harness:capture-intent`; it still uses `templates/intent.md` from this repository.

## Settings ClaimTrack passes

- Change IDs: prefix `CT`, for example CT-002-unknown-claim-guidance.
- Build scope: apps/claimtrack-web/, services/claims_api/, packages/claims_contract/ and tests/, with no `__init__.py` files. The implementer is told the same scope in words. Change both together in `intent-flow.yml`.
- Tests for build PRs, also told to the reviewers: `python3 scripts/test.py && python3 scripts/check.py`.
- Proposal commits: author ClaimTrack SDLC.
- PR comment marker: `claimtrack-agent-report`, so earlier report comments are still edited.
- Required checks on main: `validate` and `review / assess`.

## First run

In Claude Desktop, select the local repo and ask:

    /harness:capture-intent Draft CT-002-display-label. Customers should see “In review”
    for CLM-1002. Preserve the machine-readable in_review value. Include the
    existing strict response-schema constraint. Save the proposal as
    intent/CT-002-display-label/intent.md for product review.

Open a PR containing that initial intent. After its approval and merge, watch **Advance approved ClaimTrack artifacts**. Inspect and merge the generated spec, then the plan. The next PR proposes the implementation. On that PR inspect the **Verify and review ClaimTrack implementation** reports and the validation check. A reviewer can approve and merge the implementation after the checks pass. The existing release workflow handles deployment when its configured paths change.
