# ClaimTrack intent automation

Merge this overlay into the existing ClaimTrack sample. It adds two GitHub workflows and three small Python scripts. It supplies six project agent definitions, including CI versions of the existing researcher, verifier and reviewer. The CI verifier reads evidence from a separate test runner. The five original skills, CLAUDE.md, REVIEW.md and .claude/settings.json are used in place. Keep the earlier Cloud Run delivery overlay for deployment.

## What counts as approval

Use a protected main branch. A human approves a PR, then GitHub merges the first version of exactly one stage document for that change. Status text inside a Markdown file has no authority. Each new document for a given change belongs in a separate PR. The router supports distinct changes in one push. Editing existing records does not regenerate downstream work. Review downstream documents manually if upstream requirements change, or start a new intent for a new scope. The initial repository import is ignored.

| Event on GitHub | Role started by CI | Skills preloaded | Result |
|---|---|---|---|
| Author starts a change in Desktop | Main Claude session, explicitly invoke /capture-intent | capture-intent | Human opens the intent PR |
| First intent.md merges | researcher followed by designer, with research passed into design | researcher uses security and ux. Designer uses brand, ux, security and compliance | Spec PR |
| First spec.md merges | planner | security, compliance | Plan PR |
| First plan.md merges | implementer | brand, ux, security | Code and tests PR |
| A PR that adds one intent.md, spec.md or plan.md opens or changes | ethics-reviewer, then principal-reviewer, in the assess job | ethics-reviewer uses ethics. principal-reviewer uses product-need, architecture, data-performance and delivery-operations, applying the sections for that stage | Pass or fail in the required assess check, with both reports in the job log and summary |
| Implementation PR opens, reopens or changes | Deterministic test job, then verifier, reviewer, ethics-reviewer and principal-reviewer in fresh sessions | verifier uses ux and compliance. Reviewer uses security and compliance. The two personas as above, at the build stage | Check verdict and reports in the assess job log and summary |
| Implementation merges | Existing release-claims.yml | No Claude role | Staging smoke test, environment approval, promotion of the same digest |
| A production incident requires new work | On-call owner invokes /capture-intent | capture-intent | New change record linked to the incident |

The CLI selects each role with --agent, so it runs as the active agent for that headless session. This reuses Claude project subagent definitions and gives GitHub control over execution order. Each role receives the skills named in its frontmatter at startup. The researcher and designer run in separate sessions. The verifier and reviewer see the exact PR diff and test evidence. Neither executes candidate code. An ordinary CI runner executes the candidate tests first. Browser evidence remains a manual check unless you add an automated browser job.

## Install once

1. Copy .github/, .claude/ and automation/ into the original ClaimTrack repo, merging directories. Review the three replaced role definitions. If you use the starter's old manual review.yml or the optional Anthropic GitHub review integration, choose which should report findings to avoid duplicate reviews.
2. Check that the five SKILL.md files exist at .claude/skills/{capture-intent,brand,ux,security,compliance}/SKILL.md and that repository skills are enabled. Claude can skip a missing or disabled preloaded skill. Keep CLAUDE.md explicit about synthetic data and commands. The starter preloads the same policies for every ClaimTrack feature. For an API-only product, adjust the role skill lists to match your policies.
3. Enable Actions. Set the Actions repository variable CLAUDE_CODE_VERSION to an exact, tested npm version of @anthropic-ai/claude-code that supports --agent, --json-schema and skills preloading. Check the chosen version with claude --version and claude --help. Set the Actions secret ANTHROPIC_API_KEY to an API key approved for CI. Desktop sign-in is independent. The workflows install the chosen CLI on each run. Each model invocation defaults to a USD 3 estimated cap; adjust CLAIMS_BUDGET and job timeouts to your workload. The two workflows make six model calls for the initial happy path. New implementation PR commits rerun verification and review.
4. Create a GitHub App for PR publication. Disable webhooks if unused. Grant repository Contents: read/write, Pull requests: read/write, and the default Metadata permission. Install it on this repository only. Set the repository variable SDLC_APP_ID. Create the GitHub environment sdlc-publisher, restrict it to main, and place SDLC_APP_PRIVATE_KEY in its environment secrets. The publisher mints a short-lived installation token after scope validation. That token lets the new PR trigger normal CI. The publisher has no release identity or branch-protection bypass.
5. Protect main with PR approval, current checks and stale-review dismissal. Require the existing validate job and the assess check from the new PR workflow after these names have appeared. assess runs on automation/<change>/build-<sha> branches and skips other PRs. Keep implementation PRs on the generated branch. For alternate branch naming or universal reviews, change identify and the branch-protection policy together. Require human review of workflow and automation changes. Grant write access only to trusted contributors. Ordinary same-repo PR workflows can access repository secrets. Do not run untrusted fork code with the model credential.
6. Replace the sample's commented CODEOWNERS entries with real owners. For example, assign /intent/*/intent.md and /intent/*/spec.md to product owners and /intent/*/plan.md to engineering leads. Assign /.github/, /.claude/ and /automation/ to platform maintainers. Enable required code-owner review in main's ruleset. When a policy exception needs additional owners, configure the corresponding GitHub review rule or request the extra review.
7. Merge the setup by itself. Confirm the earlier release-claims.yml and its GitHub environments, required production reviewer, GCP identities and variables are installed if you want the deploy stage. The original sample's deploy.yml is a placeholder. Restrict GCP federation to the release workflow. Claude jobs need no GCP credentials.

## First run

In Claude Desktop, select the local repo and ask:

    /capture-intent Draft CT-002-display-label. Customers should see “In review”
    for CLM-1002. Preserve the machine-readable in_review value. Include the
    existing strict response-schema constraint. Save the proposal as
    intent/CT-002-display-label/intent.md for product review.

Open a PR containing that initial intent. After its approval and merge, watch **Advance approved ClaimTrack artifacts**. Inspect the generated spec PR and resolve any API-compatibility question. Approve and merge the spec, then inspect and merge the plan. The next PR proposes the implementation. On that PR inspect the **Verify and review ClaimTrack implementation** job summary and the validation check. Push corrections to the same PR if needed. A reviewer can approve and merge the implementation after the checks pass. The existing release workflow handles deployment when its configured paths change. Add a CT-002 smoke assertion to verify the new behavior during rollout.

## Execution and recovery details

The router computes added intent, spec and plan paths between the push before/after SHAs. It accepts IDs like CT-002-display-label. Multiple new stages for one change in one push fail routing. An added spec requires an intent, and an added plan requires both upstream records. Generated files enter through review. The generator has a read-only GitHub token with checkout credentials disabled. Only the implementer gets file-edit tools. A separate publisher applies the exported patch to a clean index and checks the staged file paths and modes before using its installation token. Build scope is apps/claimtrack-web/, services/claims_api/, packages/claims_contract/ and tests/. Extend the trusted validator in a separate reviewed change if needed. Preserve the same scope in the implementer prompt.

Each source merge produces a deterministic branch and PR. Rerun a failed Actions run after repairing credentials, increasing a budget or resolving a transient error. If the source workflow or an accepted document needs repair, a rerun uses the old revision. Instead, merge the repair, then start **Advance approved ClaimTrack artifacts** with **Run workflow** on main and enter the change ID. The retry runs the stage after the change's latest accepted document, using current main. It is refused from any other branch. A design or plan retry stops if its destination document already exists. Retries publish on a new branch named for the current main SHA. An existing proposal is reused rather than force-pushed. Closing a proposal stops that path. Reopen it to continue. For matrix batches, a failed generation holds publication of the batch until a successful retry.

PR verification uses the GitHub merge result for tests and the trusted base-branch agent files for assessment. A mid-run PR head change aborts that assessment; the new synchronize event starts another. Tests and role verdicts must pass. Reviewers see manual verification gaps in the report. Add actual browser tests or an explicit human review requirement for cases that need them. A successful check does not constitute human sign-off. Record findings and remediation through PRs and incident records.

Stage-document PRs get the same treatment. automation/classify.py, run from the base branch, gives a same-repo PR the build review when it comes from a generated build branch. A same-repo PR that adds exactly one intent, spec or plan document gets the gate review. The gate reviews the PR's copy of that document against the upstream records already on main. Adding documents for two stages or changes in one PR fails assess. So does a PR that cannot be classified. A PR from a fork is never reviewed by a model. If a persona fails a document, fix the document in the same PR, or record the owner's ruling on the specific item in it. Either push reruns the check. The personas accept a recorded ruling only for the item it names.

Each agent report is also posted as a PR comment, one comment per role. Later runs edit that role's comment instead of adding new ones. A separate comment job posts them with the only PR-write token in the workflow. It runs no model and no PR code. The model job keeps a read-only token. @-mentions in report text are neutralised so they notify nobody.

## References

[Claude project subagents and preloaded skills](https://code.claude.com/docs/en/sub-agents) · [Claude CLI flags](https://code.claude.com/docs/en/cli-reference) · [GitHub workflow triggers and token behavior](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow).
