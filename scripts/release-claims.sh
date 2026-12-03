#!/usr/bin/env bash
# Assumes one existing private Cloud Run service per environment, standard run.app
# URLs, reachable from the runner, and a single serving revision before release.
set -euo pipefail
target=(--project "$PROJECT" --region "$REGION")
gcloud run services describe "$SERVICE" "${target[@]}" --format=json > "$RUNNER_TEMP/before.json"
previous=$(jq -er '[.status.traffic[] | select(.percent == 100)] | select(length == 1) | .[0].revisionName' "$RUNNER_TEMP/before.json")
echo "Previous serving revision: $previous" >> "$GITHUB_STEP_SUMMARY"
tag="verify-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
gcloud run deploy "$SERVICE" "${target[@]}" --image "$IMAGE" --no-traffic --tag "$tag" --quiet
gcloud run services describe "$SERVICE" "${target[@]}" --format=json > "$RUNNER_TEMP/candidate.json"
audience=$(jq -er '.status.url' "$RUNNER_TEMP/candidate.json")
entry=$(jq -cer --arg tag "$tag" '.status.traffic[] | select(.tag == $tag)' "$RUNNER_TEMP/candidate.json")
url=$(jq -er '.url' <<< "$entry")
revision=$(jq -er '.revisionName' <<< "$entry")
[[ "$audience" == "$RUN_URL" ]]
curl -fsS --retry 3 -H "Authorization: Bearer $SMOKE_TOKEN" "$url/api/claims/CLM-1001" |
  jq -e '.id == "CLM-1001" and .status == "received"'
gcloud run services update-traffic "$SERVICE" "${target[@]}" --to-revisions="$revision=100" --quiet
echo "Released $IMAGE as $revision (previous $previous)" >> "$GITHUB_STEP_SUMMARY"
gcloud run services update-traffic "$SERVICE" "${target[@]}" --remove-tags="$tag" --quiet
