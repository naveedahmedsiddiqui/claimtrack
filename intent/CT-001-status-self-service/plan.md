# CT-001 implementation plan
Source: spec.md. Status: illustrative accepted plan.
1. Define statuses in packages/claims_contract/status.py and schema.json.
2. Implement the local read-only API and four synthetic records.
3. Implement apps/claimtrack-web/src/index.html using safe DOM updates.
4. Add unit, HTTP integration and static-asset smoke tests.
5. Run scripts/test.py and scripts/check.py; perform manual browser checks.
## Proof mapping
R1/R2 -> service unit and contract tests.
R3 -> HTTP integration tests.
R4 -> HTTP/static-asset smoke checks plus tests/visual/checklist.md manually.
R5 -> loopback bind inspection and synthetic fixture review.
## Risks / deviations
No browser automation is bundled. The HTTP smoke test is not a browser E2E test.
Update this plan alongside implementation if scope changes.
