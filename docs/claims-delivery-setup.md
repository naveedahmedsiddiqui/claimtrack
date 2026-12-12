# Ship a ClaimTrack change with Claude, GitHub Actions and Google Cloud Run

This overlay assumes github.com, GitHub-hosted Linux runners, one billed GCP project, one region, one Artifact Registry Docker repository and two private Cloud Run services. The supplied app serves synthetic fixtures. The "production" environment in this exercise demonstrates promotion and approval. A customer rollout needs a production HTTP server, user authentication, per-claim authorization and an appropriate data store.

## 1. Prepare the repository and workstation

Copy the overlay's .github/, scripts/ and infra/ directories into the original ClaimTrack root, merging directories. Keep validate.yml. release-claims.yml is the real release path. The original deploy.yml is an unrelated manual placeholder and can be retired in the setup PR. Put the baseline on GitHub with main as the default branch. Install Git, Python 3.10+ and optionally Docker for the container exercise. The administrator doing the bootstrap also needs gcloud, gh, billing and authority to enable APIs, configure IAM and create Cloud Run services. Add gha-creds-*.json to .gitignore. The container build uses a narrow context allowlist.

Install Claude Desktop from https://claude.com/download, sign in with an account entitled to Claude Code and open the Code workspace. Select the local computer and the cloned monorepo root. Start a fresh session. For the optional GitHub App quick setup install the Claude Code CLI as described in https://code.claude.com/docs/en/quickstart and the GitHub CLI. Desktop alone can do the feature work.

Run from the repo root:

    python3 scripts/test.py
    python3 scripts/check.py
    python3 scripts/dev.py

Open http://127.0.0.1:8080 and look up CLM-1001. Stop the server. To check agent setup, ask Claude to identify the two validation commands from CLAUDE.md, the security skill and the harness:verifier agent's instructions. Check its answers against the files. Review .claude/settings.json and the harness plugin's hook (plugins/harness/hooks/ in dev-harness) before trusting the checkout. Test the narrow hook with a simulated Write payload for .env and verify exit 2. The harness:verifier agent is a role invoked within Claude Code.

## 2. Bootstrap GCP once as a platform administrator

The commands below are for Bash. Supply your own values. The sample assumes new resources, the default run.app URL, IAM-protected invocation and network ingress reachable by the GitHub-hosted runner. An internal-only service needs a runner with a network route to it. The services and image repository are in the same project.

    export PROJECT=your-project-id REGION=us-central1 AR=claims-images
    export REPO=your-org/your-repo
    NUMBER=$(gcloud projects describe "$PROJECT" --format='value(projectNumber)')
    REPO_ID=$(gh api "repos/$REPO" --jq '.id')
    OWNER_ID=$(gh api "repos/$REPO" --jq '.owner.id')
    gcloud services enable run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com iamcredentials.googleapis.com sts.googleapis.com --project="$PROJECT"
    gcloud artifacts repositories create "$AR" --project="$PROJECT" --location="$REGION" --repository-format=docker
    gcloud iam workload-identity-pools create claims-gh --location=global --project="$PROJECT" --display-name="Claims GitHub"
    gcloud iam workload-identity-pools providers create-oidc actions --project="$PROJECT" --location=global --workload-identity-pool=claims-gh --issuer-uri=https://token.actions.githubusercontent.com --display-name="Claims release workflow" --attribute-mapping="google.subject=assertion.sub,attribute.environment=assertion.environment" --attribute-condition="assertion.repository_owner_id=='$OWNER_ID' && assertion.repository_id=='$REPO_ID' && assertion.ref=='refs/heads/main' && assertion.event_name=='push' && assertion.workflow_ref=='$REPO/.github/workflows/release-claims.yml@refs/heads/main'"
    POOL="projects/$NUMBER/locations/global/workloadIdentityPools/claims-gh"
    echo "WIF_PROVIDER=$POOL/providers/actions"

Use this pool exclusively for the release provider. The provider checks the exact repo, workflow and main-branch push. The following bindings further restrict each deployer to its named GitHub environment. For organizations that customize GitHub OIDC claims, confirm those claims against the actual token metadata. Use the service account email for DEPLOY_SA and the numeric project number in WIF_PROVIDER.

    for envname in staging production; do
      svc="claims-$envname"
      deploy="claims-deploy-$envname"
      runtime="claims-app-$envname"
      deploy_sa="$deploy@$PROJECT.iam.gserviceaccount.com"
      app_sa="$runtime@$PROJECT.iam.gserviceaccount.com"
      gcloud iam service-accounts create "$deploy" --project="$PROJECT"
      gcloud iam service-accounts create "$runtime" --project="$PROJECT"
      # Establish the initial private service as admin. The CI deployer updates this resource.
      gcloud run deploy "$svc" --project="$PROJECT" --region="$REGION" --image=us-docker.pkg.dev/cloudrun/container/hello --service-account="$app_sa" --no-allow-unauthenticated --quiet
      gcloud iam service-accounts add-iam-policy-binding "$deploy_sa" --project="$PROJECT" --role=roles/iam.workloadIdentityUser --member="principalSet://iam.googleapis.com/$POOL/attribute.environment/$envname"
      gcloud iam service-accounts add-iam-policy-binding "$app_sa" --project="$PROJECT" --role=roles/iam.serviceAccountUser --member="serviceAccount:$deploy_sa"
      for role in roles/run.developer roles/run.invoker; do
        gcloud run services add-iam-policy-binding "$svc" --project="$PROJECT" --region="$REGION" --member="serviceAccount:$deploy_sa" --role="$role"
      done
      ar_role=roles/artifactregistry.reader
      if [ "$envname" = staging ]; then ar_role=roles/artifactregistry.writer; fi
      gcloud artifacts repositories add-iam-policy-binding "$AR" --project="$PROJECT" --location="$REGION" --member="serviceAccount:$deploy_sa" --role="$ar_role"
      gcloud run services describe "$svc" --project="$PROJECT" --region="$REGION" --format='value(status.url)'
    done

Keep the runtime accounts without project-wide privileges. Add resource-specific permissions only for application dependencies. Allow IAM changes time to propagate before the first release. Ensure the bootstrap admin can act as both runtime accounts. Check the Cloud Run IAM invoker check is enabled, with no public invoker binding. A protected but internet-reachable service is distinct from an internal-ingress service.

## 3. Configure GitHub before merging release changes

Under Settings → Environments create staging and production. Restrict deployments in each to main. Configure a required reviewer for production, prevent self-review where appropriate and verify protection is supported by your repository's visibility and GitHub plan. Use an independently enforced approval mechanism if your plan lacks it. A job naming an environment alone creates no approval requirement.

Under Settings → Secrets and variables → Actions, set repository **variables** GCP_PROJECT_ID, GCP_REGION, AR_REPO and WIF_PROVIDER. Set these **environment variables** separately in each environment:

| Variable | staging | production |
|---|---|---|
| RUN_SERVICE | claims-staging | claims-production |
| DEPLOY_SA | claims-deploy-staging@PROJECT.iam.gserviceaccount.com | claims-deploy-production@PROJECT.iam.gserviceaccount.com |
| RUN_URL | canonical URL printed for staging | canonical URL printed for production |

Enable Actions and allow the checkout, setup-python, Google auth and setup-gcloud actions. Protect main with a PR, an approving human and the passing validate check from validate.yml. Run validation once so the check can be selected by its exact name. Assign real CODEOWNERS for workflows, release scripts and runtime configuration and enable required code-owner review. Only the deployment jobs request id-token: write. WIF issues short-lived credentials on each eligible run.

Optional agent participation in GitHub: as a repository admin run gh auth login, start claude in the checkout and enter /install-github-app. Select the repository and the mentions or PR review workflow, configure its Anthropic credential and review the generated PR. Grant the review/mentions workflow no deployment permissions. The WIF provider here trusts only the release workflow. GitHub-hosted Claude is optional for ordinary tests and releases.

## 4. Rehearse the delivery path

Build the private demo image locally with Docker:

    docker build -f infra/claims/Dockerfile -t claimtrack:local .
    docker run --rm -p 127.0.0.1:8080:8080 claimtrack:local

Request /api/claims/CLM-1001 and confirm HTTP 200 and status received. The dedicated container entry point listens on 0.0.0.0 and reads PORT. Local development still uses scripts/dev.py.

Merge the setup PR after configuring environments. A matching push to main runs verification, builds the image once, pushes it to Artifact Registry and captures its sha256 digest. Each deployment job creates a tagged Cloud Run revision with zero ordinary traffic. The smoke request uses the tag URL and an ID token whose audience is the canonical service URL. On success the script moves traffic to that revision. Production waits for its GitHub environment approval and reuses the staging digest. Inspect the Actions summary for the previous and released revisions. On a failed candidate smoke check the previous revision continues serving. Inspect the candidate's Cloud Run logs, then remove its leftover verification tag after investigation.

The smoke test uses a synthetic fixture and is appropriate only for this exercise. Substitute an authorized synthetic tenant or safe readiness endpoint before adapting to a live system. For long deployments refresh the smoke ID token immediately before the smoke request if it expires. The example assumes one revision serves 100% before release. Review the commit and digest before approving or rerunning any old release.

## 5. Deliver a feature

Create a feature branch or use a Claude Desktop worktree based on current main. For CT-002, add an optional user-facing display label to the claim-status response and use it on the screen. A concrete acceptance example is CLM-1002 returning status=in_review and display_label=In review, with next_step preserved. The current contract rejects extra properties, so spec.md must explicitly address strict consumers before changing it. An easier compatible alternative is a UI-only copy change.

1. In Plan mode ask Claude to read CLAUDE.md, the existing CT-001 records, schema, endpoint and tests. Ask for a proposed intent, spec and implementation plan, including API compatibility, unknown-ID behavior and acceptance checks.
2. Review the proposal. Switch to an edit-capable mode to save intent/CT-002-display-label/{intent,spec,plan}.md. Resolve the contract decision before implementation. Record approvals in your normal PR or issue system.
3. Ask Claude to implement the agreed plan, including contract and UI tests for all four statuses, retain the 400/404 cases and run python3 scripts/test.py and python3 scripts/check.py. Update the existing exact-response-key checks when the approved response shape changes. Ask the verifier to exercise the new behavior; check the page in a browser.
4. Push the feature branch and open a PR linking CT-002 and actual results. Review the diff, require successful CI and merge. If more services join the monorepo, include shared contracts and build inputs in the relevant service release filters.
5. Inspect the staging result and exercise the new feature there before approving production. Add a feature-specific smoke assertion when the new behavior matters for release. On production, verify service traffic, latency, error rate and logs. Record the PR, commit, image digest, revision and run URL in the change record.

Rollback command for an operator with permission, using the previous revision from the release summary:

    gcloud run services update-traffic claims-production --project="$PROJECT" --region="$REGION" --to-revisions="PREVIOUS_REVISION=100"

Verify recovery and reconcile the code through a PR. Traffic rollback does not reverse data migrations. Rehearse in staging first.

## Setup references

[Claude Desktop](https://code.claude.com/docs/en/desktop) · [Claude GitHub Actions](https://code.claude.com/docs/en/github-actions) · [Google federation setup](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines) · [Google auth action](https://github.com/google-github-actions/auth) · [GitHub deployment protection](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) · [Cloud Run contract](https://docs.cloud.google.com/run/docs/container-contract) · [Deploying images](https://docs.cloud.google.com/run/docs/deploying) · [Traffic and rollback](https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration)
