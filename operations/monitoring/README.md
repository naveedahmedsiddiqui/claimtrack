# Wiring monitoring
bands.yaml is a human-readable policy example; detect.py does not parse it.
The sample intentionally supplies only a tested tier calculation.
Production integration must collect metric samples, compute a valid rolling baseline,
load/validate the policy, map the tier to allowed capabilities, and persist evidence.
Missing data should alert the owner, not trigger a speculative remediation.
For tier 2, invoke an approved read-only diagnostic runner. For tier 3, create an
intent or PR. Executing an approved rollback still requires an independently enforced
runbook authorization. No live monitor, scheduler or automated action is installed here.
