# Roll back a release
Preconditions: approved target artifact exists; the operator/runner has the required
protected-environment authorization; migration compatibility has been checked.
1. Identify the failing deployment and last known-good immutable artifact.
2. Invoke the approved deployment platform rollback tool.
3. Verify health and that error metrics return to baseline.
4. Record artifact IDs, authorization and monitoring evidence in the incident record.
Rehearse in staging before enabling automated rollback.
No rollback command is supplied because this sample has no deployment platform.
