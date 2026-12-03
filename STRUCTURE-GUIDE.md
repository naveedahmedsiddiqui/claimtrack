# ClaimTrack: purpose of every node

This is an original example layout extending the earlier proposed tree. It is not a layout prescribed verbatim by Anthropic. It represents **one product**: a browser UI and API served together locally. `apps/`, `services/`, and `packages/` separate responsibilities within that product.

Read `README.md` first. Every path below is relative to this sample's root. All people, approvals, incidents and customer records are illustrative.

## Complete tree

```text
claimtrack-monorepo/
├── .claude/
│   ├── agents/
│   │   ├── researcher.md
│   │   ├── reviewer.md
│   │   └── verifier.md
│   ├── hooks/
│   │   └── protect_paths.py
│   ├── skills/
│   │   ├── brand/
│   │   │   └── SKILL.md
│   │   ├── capture-intent/
│   │   │   └── SKILL.md
│   │   ├── compliance/
│   │   │   └── SKILL.md
│   │   ├── security/
│   │   │   └── SKILL.md
│   │   └── ux/
│   │       └── SKILL.md
│   └── settings.json
├── .github/
│   ├── workflows/
│   │   ├── agent-evals.yml
│   │   ├── deploy.yml
│   │   ├── review.yml
│   │   ├── scheduled-scans.yml
│   │   └── validate.yml
│   └── CODEOWNERS
├── apps/
│   └── claimtrack-web/
│       ├── src/
│       │   └── index.html
│       └── tests/
│           └── manual.md
├── evals/
│   ├── cases/
│   │   └── paid-status.json
│   ├── fixtures/
│   │   └── incident-paid-state.md
│   ├── README.md
│   └── check.sh
├── infra/
│   └── environments.yaml
├── intent/
│   └── CT-001-status-self-service/
│       ├── designs/
│       │   └── status-screen.md
│       ├── intent.md
│       ├── plan.md
│       ├── provenance.yaml
│       └── spec.md
├── operations/
│   ├── incidents/
│   │   └── INC-001/
│   │       └── incident.md
│   ├── monitoring/
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_detect.py
│   │   ├── README.md
│   │   ├── __init__.py
│   │   ├── bands.yaml
│   │   └── detect.py
│   ├── runbooks/
│   │   ├── deploy.md
│   │   └── rollback.md
│   ├── security/
│   │   └── scan-policy.yaml
│   ├── __init__.py
│   └── lessons.md
├── packages/
│   ├── claims_contract/
│   │   ├── __init__.py
│   │   ├── schema.json
│   │   └── status.py
│   └── __init__.py
├── scripts/
│   ├── check.py
│   ├── dev.py
│   └── test.py
├── services/
│   ├── claims_api/
│   │   ├── src/
│   │   │   ├── __init__.py
│   │   │   └── app.py
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_status.py
│   │   └── __init__.py
│   └── __init__.py
├── templates/
│   ├── incident.md
│   ├── intent.md
│   ├── plan.md
│   └── spec.md
├── tests/
│   ├── e2e/
│   │   ├── __init__.py
│   │   └── test_http_smoke.py
│   ├── guardrails/
│   │   ├── __init__.py
│   │   └── test_protect_paths.py
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_http.py
│   ├── visual/
│   │   └── checklist.md
│   └── __init__.py
├── .gitignore
├── CLAUDE.md
├── README.md
├── REVIEW.md
├── STRUCTURE-GUIDE.md
└── VALIDATION.md
```

## Directory purposes

| Directory | Purpose | Example use |
|---|---|---|
| `.claude/` | Claude Code configuration shared with this repository. | `.claude/settings.json` |
| `.claude/agents/` | Reusable helper-agent roles, not deployed services. | `.claude/agents/verifier.md` |
| `.claude/hooks/` | Fast scripts run at selected tool boundaries. | `.claude/hooks/protect_paths.py` |
| `.claude/skills/` | Task-specific organizational knowledge, not application code. | `.claude/skills/capture-intent/SKILL.md` |
| `.claude/skills/brand/` | Packages the brand skill; SKILL.md defines its trigger and instructions. | `.claude/skills/brand/SKILL.md` |
| `.claude/skills/capture-intent/` | Packages the capture-intent skill; SKILL.md defines its trigger and instructions. | `.claude/skills/capture-intent/SKILL.md` |
| `.claude/skills/compliance/` | Packages the compliance skill; SKILL.md defines its trigger and instructions. | `.claude/skills/compliance/SKILL.md` |
| `.claude/skills/security/` | Packages the security skill; SKILL.md defines its trigger and instructions. | `.claude/skills/security/SKILL.md` |
| `.claude/skills/ux/` | Packages the ux skill; SKILL.md defines its trigger and instructions. | `.claude/skills/ux/SKILL.md` |
| `.github/` | Hosting-platform automation and ownership rules. | `.github/workflows/validate.yml` |
| `.github/workflows/` | CI job definitions; validate runs, other files are explicit integration templates. | `.github/workflows/validate.yml` |
| `apps/` | User-facing application projects; only one application is supplied. | `apps/claimtrack-web/src/index.html` |
| `apps/claimtrack-web/` | ClaimTrack browser UI. | `apps/claimtrack-web/src/index.html` |
| `apps/claimtrack-web/src/` | Files sent to the browser. | `apps/claimtrack-web/src/index.html` |
| `apps/claimtrack-web/tests/` | UI-specific interaction checks. | `apps/claimtrack-web/tests/manual.md` |
| `evals/` | Evaluations of the coding agent, distinct from tests of the app. | `evals/cases/paid-status.json` |
| `evals/cases/` | Task prompts, context and acceptance rubrics. | `evals/cases/paid-status.json` |
| `evals/fixtures/` | Stable failure descriptions or inputs for evaluation. | `evals/fixtures/incident-paid-state.md` |
| `infra/` | Desired environment definitions; no cloud resources are provisioned. | `infra/environments.yaml` |
| `intent/` | One canonical artifact chain per change, including changes spanning multiple components. | `intent/CT-001-status-self-service/intent.md` |
| `intent/CT-001-status-self-service/` | The complete CT-001 planning package, retained after implementation. | `intent/CT-001-status-self-service/intent.md` |
| `intent/CT-001-status-self-service/designs/` | Design references for this specific change. | `intent/CT-001-status-self-service/designs/status-screen.md` |
| `operations/` | Maintenance policies, recovery procedures and learning records. | `operations/monitoring/bands.yaml` |
| `operations/incidents/` | Historical incident records identified by stable IDs. | `operations/incidents/INC-001/incident.md` |
| `operations/incidents/INC-001/` | One explicitly fictional incident and follow-up links. | `operations/incidents/INC-001/incident.md` |
| `operations/monitoring/` | Anomaly policy and deterministic detector building block. | `operations/monitoring/bands.yaml` |
| `operations/monitoring/tests/` | Boundary and invalid-input tests for the detector. | `operations/monitoring/tests/test_detect.py` |
| `operations/runbooks/` | Repeatable deployment and recovery procedures. | `operations/runbooks/deploy.md` |
| `operations/security/` | Scheduled scan policy and finding-routing rules. | `operations/security/scan-policy.yaml` |
| `packages/` | Reusable contracts or libraries rather than independently deployed components. | `packages/claims_contract/status.py` |
| `packages/claims_contract/` | The shared status vocabulary and JSON schema. | `packages/claims_contract/status.py` |
| `scripts/` | Consistent local and CI command entry points. | `scripts/dev.py` |
| `services/` | Backend components serving the same product; this does not imply a second app. | `services/claims_api/src/app.py` |
| `services/claims_api/` | The one ClaimTrack backend. | `services/claims_api/src/app.py` |
| `services/claims_api/src/` | HTTP handler and application logic. | `services/claims_api/src/app.py` |
| `services/claims_api/tests/` | Tests close to the service logic. | `services/claims_api/tests/test_status.py` |
| `templates/` | Blank forms copied into concrete change/incident records. | `templates/intent.md` |
| `tests/` | Verification spanning components, plus guardrail tests. | `tests/integration/test_http.py` |
| `tests/e2e/` | User-journey test location; the supplied test is only an HTTP delivery smoke check. | `tests/e2e/test_http_smoke.py` |
| `tests/guardrails/` | Tests for agent-tooling guardrails. | `tests/guardrails/test_protect_paths.py` |
| `tests/integration/` | Actual HTTP requests against an ephemeral local server. | `tests/integration/test_http.py` |
| `tests/visual/` | Manual visual checks and eventual screenshot baselines. | `tests/visual/checklist.md` |

## File purposes and concrete examples

Open any file in the tree to see its complete sample content.

| File | Purpose | Concrete example |
|---|---|---|
| [`.claude/agents/researcher.md`](.claude/agents/researcher.md) | Definition of a reusable scoped helper; no automatic invocation implied. | Explore the repository before planning a ClaimTrack change. |
| [`.claude/agents/reviewer.md`](.claude/agents/reviewer.md) | Definition of a reusable scoped helper; no automatic invocation implied. | Review a ClaimTrack change against policy and accepted artifacts. |
| [`.claude/agents/verifier.md`](.claude/agents/verifier.md) | Definition of a reusable scoped helper; no automatic invocation implied. | Verify a completed ClaimTrack implementation. |
| [`.claude/hooks/protect_paths.py`](.claude/hooks/protect_paths.py) | Example fast pre-edit guardrail; shell writes require separate controls. | Editing .env.local is blocked with exit code 2. |
| [`.claude/settings.json`](.claude/settings.json) | Wires repository hooks into Claude Code sessions. | An Edit tool call runs protect_paths.py before the edit. |
| [`.claude/skills/brand/SKILL.md`](.claude/skills/brand/SKILL.md) | Reusable task-specific guidance; advisory until backed by checks. | Use when changing ClaimTrack user-facing copy or visuals. |
| [`.claude/skills/capture-intent/SKILL.md`](.claude/skills/capture-intent/SKILL.md) | Reusable task-specific guidance; advisory until backed by checks. | Use when capturing a new ClaimTrack feature or incident-derived change. |
| [`.claude/skills/compliance/SKILL.md`](.claude/skills/compliance/SKILL.md) | Reusable task-specific guidance; advisory until backed by checks. | Use when writing a spec, reviewing a change, or preparing a release. |
| [`.claude/skills/security/SKILL.md`](.claude/skills/security/SKILL.md) | Reusable task-specific guidance; advisory until backed by checks. | Use when modifying ClaimTrack endpoints, UI rendering, or data access. |
| [`.claude/skills/ux/SKILL.md`](.claude/skills/ux/SKILL.md) | Reusable task-specific guidance; advisory until backed by checks. | Use when designing or implementing the claim-status screen. |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) | Proposed ownership boundaries; requires real teams and branch-protection rules. | Security owns security-policy changes once valid owners are configured. |
| [`.github/workflows/agent-evals.yml`](.github/workflows/agent-evals.yml) | Deliberately fails if manually invoked until the named integration is implemented. | Provision an isolated agent runner and unsolved task seed; run each case and score the rubric. See evals/README.md. |
| [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) | Deliberately fails if manually invoked until the named integration is implemented. | Configure a deployment platform, protected environments and identity-aware authorization. Follow operations/runbooks/deploy.md. |
| [`.github/workflows/review.yml`](.github/workflows/review.yml) | Deliberately fails if manually invoked until the named integration is implemented. | Install your review integration, load REVIEW.md, and publish findings to the PR. Configure code-owner approval server-side. |
| [`.github/workflows/scheduled-scans.yml`](.github/workflows/scheduled-scans.yml) | Deliberately fails if manually invoked until the named integration is implemented. | Configure your approved scanners and schedule according to operations/security/scan-policy.yaml; route findings through PR or intent. |
| [`.github/workflows/validate.yml`](.github/workflows/validate.yml) | Executable CI example for application tests and consistency checks. | A PR changing the status endpoint runs unit and HTTP checks. |
| [`.gitignore`](.gitignore) | Keeps local configuration and generated evidence out of commits. | A local eval transcript under artifacts/ is excluded. |
| [`CLAUDE.md`](CLAUDE.md) | Shared instructions read by the coding agent; keep short and link deeper records. | An agent learns the test command before changing the status endpoint. |
| [`REVIEW.md`](REVIEW.md) | Instructions for review, separate from general coding context. | A reviewer flags a fifth unsupported state as a contract mismatch. |
| [`apps/claimtrack-web/src/index.html`](apps/claimtrack-web/src/index.html) | User-facing web application source. | Submitting CLM-1001 renders Received and its next step. |
| [`apps/claimtrack-web/tests/manual.md`](apps/claimtrack-web/tests/manual.md) | App-specific checks that need a browser or assistive technology. | An unknown claim must clear the previous successful status. |
| [`evals/README.md`](evals/README.md) | Explains the missing runner, isolation and scoring integration. | Compare two skill versions on the same pre-change seed and rubric. |
| [`evals/cases/paid-status.json`](evals/cases/paid-status.json) | A task for measuring agent behavior after instruction/model changes. | A new UX skill must not cause the agent to drop the Paid state. |
| [`evals/check.sh`](evals/check.sh) | Runs objective checks after an agent attempt in an isolated checkout. | A model run that breaks status tests fails these checks. |
| [`evals/fixtures/incident-paid-state.md`](evals/fixtures/incident-paid-state.md) | Fixed inputs or historical failure descriptions supplied to agent evals. | Replays the omitted-Paid failure class. |
| [`infra/environments.yaml`](infra/environments.yaml) | Describes environment boundaries and future deployment prerequisites. | Production is explicitly disabled until identity and release controls exist. |
| [`intent/CT-001-status-self-service/designs/status-screen.md`](intent/CT-001-status-self-service/designs/status-screen.md) | Design assets and state descriptions tied to this change. | The sketch defines both the status and its next-step text. |
| [`intent/CT-001-status-self-service/intent.md`](intent/CT-001-status-self-service/intent.md) | PLAN: captures why a change is wanted before choosing its implementation. | CT-001 requests self-service status to reduce support enquiries. |
| [`intent/CT-001-status-self-service/plan.md`](intent/CT-001-status-self-service/plan.md) | BUILD: records implementation order, affected paths, risks and proof. | The plan calls for an HTTP test proving unknown IDs return 404. |
| [`intent/CT-001-status-self-service/provenance.yaml`](intent/CT-001-status-self-service/provenance.yaml) | Proposed metadata for navigating artifact provenance and external records. | A real execution would record its PR and CI URLs here. |
| [`intent/CT-001-status-self-service/spec.md`](intent/CT-001-status-self-service/spec.md) | DESIGN: translates intent into testable requirements and a proposed design. | R3 distinguishes malformed input from an unknown claim. |
| [`operations/incidents/INC-001/incident.md`](operations/incidents/INC-001/incident.md) | MAINTAIN: durable incident diagnosis, response and follow-up links. | The failure becomes both an implementation test and an agent-eval case. |
| [`operations/lessons.md`](operations/lessons.md) | Curated reusable lessons, separate from the detailed incident record. | A future investigation learns why all four states need coverage. |
| [`operations/monitoring/README.md`](operations/monitoring/README.md) | Documents the boundary between sample detector and a working operational loop. | The monitoring adapter would convert a diagnosed breach into a new intent folder. |
| [`operations/monitoring/bands.yaml`](operations/monitoring/bands.yaml) | Versioned monitoring policy describing thresholds and permitted responses. | A 2.4-sigma breach allows diagnosis, with no code or deployment write. |
| [`operations/monitoring/detect.py`](operations/monitoring/detect.py) | Deterministic anomaly classification before any model is invoked. | A 5% error rate against mean 1% and stddev 1% gives tier 3. |
| [`operations/monitoring/tests/test_detect.py`](operations/monitoring/tests/test_detect.py) | Tests detection boundaries so model judgment cannot change tier arithmetic. | A missing/zero-variance baseline fails instead of escalating arbitrarily. |
| [`operations/runbooks/deploy.md`](operations/runbooks/deploy.md) | Repeatable release procedure and evidence requirements. | A future release records artifact digest and environment approval URL. |
| [`operations/runbooks/rollback.md`](operations/runbooks/rollback.md) | Recovery instructions an authorized operator or agent can follow. | INC-001 would link the rollback run and verified recovery evidence. |
| [`operations/security/scan-policy.yaml`](operations/security/scan-policy.yaml) | Security scan coverage, cadence, ownership and routing policy. | A cross-service authorization gap becomes a new intent instead of an ad hoc patch. |
| [`packages/claims_contract/schema.json`](packages/claims_contract/schema.json) | Language-neutral API contract for tooling and other consumers. | A schema-aware client knows status must be one of four values. |
| [`packages/claims_contract/status.py`](packages/claims_contract/status.py) | Shared domain vocabulary used by the API. | approved maps to an accurate next step without promising a date. |
| [`scripts/check.py`](scripts/check.py) | Fast source and fixture checks without installing tooling. | Fails if schema.json loses a state still present in the domain mapping. |
| [`scripts/dev.py`](scripts/dev.py) | One-command local development entry point. | python3 scripts/dev.py serves the UI and API together. |
| [`scripts/test.py`](scripts/test.py) | Runs all bundled automated test groups from any working directory. | CI and a local coding agent use exactly the same test entry point. |
| [`services/claims_api/src/app.py`](services/claims_api/src/app.py) | Read-only service implementation; also serves the single application UI. | GET /api/claims/CLM-1002 returns in_review. |
| [`services/claims_api/tests/test_status.py`](services/claims_api/tests/test_status.py) | Service-local unit tests for business behavior and input boundaries. | A path traversal string must raise ValueError. |
| [`templates/incident.md`](templates/incident.md) | Reusable starting form; instantiate it under a change or incident ID. | Copy into a new record and replace placeholders before review. |
| [`templates/intent.md`](templates/intent.md) | Reusable starting form; instantiate it under a change or incident ID. | Copy into a new record and replace placeholders before review. |
| [`templates/plan.md`](templates/plan.md) | Reusable starting form; instantiate it under a change or incident ID. | Copy into a new record and replace placeholders before review. |
| [`templates/spec.md`](templates/spec.md) | Reusable starting form; instantiate it under a change or incident ID. | Copy into a new record and replace placeholders before review. |
| [`tests/e2e/test_http_smoke.py`](tests/e2e/test_http_smoke.py) | Home for full user-journey tests; current sample supplies HTTP smoke only. | A future browser E2E test would submit the form and assert visible Paid text. |
| [`tests/guardrails/test_protect_paths.py`](tests/guardrails/test_protect_paths.py) | Tests for the sample tool-level guardrail. | A nested secrets/key path is blocked while app.py is allowed. |
| [`tests/integration/test_http.py`](tests/integration/test_http.py) | Tests the real HTTP service across handler and domain boundaries. | CLM-9999 produces an HTTP 404 response. |
| [`tests/visual/checklist.md`](tests/visual/checklist.md) | Shared visual acceptance guidance and location for future baseline setup. | At 375px the input and button must stay inside the viewport. |

| [`VALIDATION.md`](VALIDATION.md) | Records what was actually checked and what remains manual or unconfigured. | Nine automated tests passed. |
| `README.md` | Entry point: run commands, limitations and lifecycle walkthrough. | A new developer starts the local app. |
| `STRUCTURE-GUIDE.md` | This exhaustive directory and file index. | A product owner finds where a spec belongs. |
| `**/__init__.py` | Each of these empty-behavior Python markers makes its directory importable. | The test runner imports a nested test module. |

## How one change travels through the folders

1. **Plan:** copy `templates/intent.md` to `intent/CT-002-status-history/intent.md`; describe the desired history screen. Keep one change ID even if both UI and API will change.
2. **Design:** write `spec.md` beside that intent, and place the history-screen sketch in its `designs/` folder. Resolve policy questions with the relevant owner.
3. **Build:** commit an accepted `plan.md`, then modify the UI in `apps/`, API in `services/`, and contracts in `packages/` as needed. Skills guide decisions; hooks catch their narrow supported cases.
4. **Test:** add service-local tests and cross-component tests. Run `scripts/test.py` and `scripts/check.py`; attach real visual evidence separately. When agent instructions change, run the separately provisioned agent-eval harness.
5. **Deploy:** the PR links CT-002 and actual check results. Review follows `REVIEW.md`; real platform rules enforce approval and deployment gates. The deployment and rollback runbooks identify the operational procedure.
6. **Maintain:** a monitor or scanner creates an incident or finding. Small fixes use the normal PR gate; broader work gets a new intent folder. Add tests, evals and concise lessons for the failure class.

## Records that should usually stay outside the repository

- PR discussions, signed-in approvals and merge decisions: source-control platform.
- Full logs, screenshots and eval transcripts: access-controlled CI/artifact storage.
- Live metrics and session telemetry: observability platform.
- Secrets, production credentials and mandatory managed settings: approved secret/admin systems.
- Security findings: the declared security system of record, with repository links.

Store configuration, curated lessons and durable links in git. Avoid duplicating an authoritative record into several competing copies. `provenance.yaml` is a suggested link index, not an approval system.

## Scope of the supplied automation

`validate.yml` is an executable GitHub Actions example; only its underlying commands were run locally here. The other workflow files are manual-only, deliberately failing integration templates. They cannot quietly report success for an absent integration. No scanner, agent runner, scheduler, monitor, cloud environment or production release has been installed. The eval checks run ordinary application checks after an agent attempt; they do not generate or score that attempt themselves.

`bands.yaml` and `detect.py` illustrate a simple one-sided sigma policy, not a complete statistical monitoring system. The detector does not read YAML. `.claude/hooks/protect_paths.py` protects the specified file tools only; it does not constrain shell commands or establish an enterprise security boundary.

## Relationship to the playbook

The original playbook names specific artifact and Claude configuration paths; the broader application/operations hierarchy and provenance file here are design choices for this example. Reference: [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).
