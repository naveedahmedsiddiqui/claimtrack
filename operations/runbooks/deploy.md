# Deploy ClaimTrack
Local demo: python3 scripts/dev.py. Stop with Ctrl-C.
Staging/production deployment is not implemented.
Before adding it: select hosting, implement authentication and per-claim ownership,
use scoped short-lived credentials, and configure protected environments in CI.
A release record must identify the immutable artifact, commit, checks, approver,
rollback target and run URL. A text file or environment variable is not proof of approval.
