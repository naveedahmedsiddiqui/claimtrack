# ClaimTrack SDLC monorepo example

A runnable local demonstration of one claims-status product, surrounded by sample SDLC records and configuration. See [the complete structure guide](STRUCTURE-GUIDE.md) for the purpose and example use of every directory and file.

## Run

Requirements: Python 3.10 or newer; no runtime packages to install.
From this folder:

```sh
python3 scripts/test.py
python3 scripts/check.py
python3 scripts/dev.py
```

Open http://127.0.0.1:8080. Try CLM-1001, CLM-1002, CLM-1003 and CLM-1004, then CLM-9999. Stop with Ctrl-C. The API and static UI share one server; do not open the HTML as a file URL.

This uses synthetic records in memory and has no authentication or persistent store. It binds to loopback for local use. It is an educational scaffold, not a customer-ready claims system.

## Where to start

- Product owner: `intent/CT-001-status-self-service/intent.md`, then `spec.md`.
- Engineer: `plan.md`, `CLAUDE.md`, then `apps/`, `services/`, `packages/`.
- Reviewer: `REVIEW.md`, the change records and actual test evidence.
- Platform owner: `.claude/`, `.github/`, `infra/`, `evals/`.
- On-call/security: `operations/`, including the fictional INC-001.

## What is functional

The local UI/API, four-state business logic, input checks, Python/JSON checks,
HTTP tests, deterministic anomaly-tier function and narrow file-tool hook.
`validate.yml` provides a CI example for the same local verification commands.

## What needs integration

Browser E2E/visual automation, real agent-eval execution, policy scoring, hosted
review, scanner execution, baseline collection, scheduled monitoring, deployment,
identity-aware approval enforcement, authentication and claim ownership.
The four integration workflow templates are manual-only and deliberately fail with
setup instructions. No actual approvals, incidents, scans or model runs are claimed.

For production, configure server-side branch protection and environment authorization;
repository instructions and text approval records cannot enforce those controls.

The documentation separates application tests from evaluations of the coding agent,
and separates example policy/configuration from a running operational system.

See [VALIDATION.md](VALIDATION.md) for the executed checks and limits.
