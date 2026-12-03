# CT-001 requirements and design
Source: intent.md. Status: illustrative accepted design.
## Requirements
R1: GET /api/claims/CLM-1001 returns id, status and next_step.
R2: Support received, in_review, approved, paid via the shared contract.
R3: Unknown valid IDs return 404; malformed IDs return 400.
R4: The web page renders a status or error using an accessible live region.
R5: Serve only synthetic data on 127.0.0.1.
## Design
Static HTML/JS calls a same-origin endpoint. A Python handler serves both.
packages/claims_contract owns status labels and next-step text.
## Acceptance examples
CLM-1001 -> received; CLM-1004 -> paid; CLM-9999 -> 404.
## Concerns
No identity or ownership checks: this local demo cannot be exposed as a customer service.
See designs/status-screen.md. Production security decisions need a separate change.
