# INC-001 — Synthetic example: Paid status missing
Type: fictional training record. No actual incident occurred.
Symptom: a hypothetical UI mapping omitted the paid state.
Impact: a customer with a paid claim would see an unclear status.
Cause: duplicated vocabulary drifted between UI and API.
Proposed remediation: keep a shared contract and test all four states.
Follow-up: intent/CT-001-status-self-service/intent.md (initial illustrative implementation).
Regression: evals/cases/paid-status.json and services/claims_api/tests/test_status.py.
Evidence/approval/recovery URLs: absent; populate only after real execution.
