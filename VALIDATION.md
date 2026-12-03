# Validation of this sample

Executed locally on December 2, 2026:

- `python3 scripts/test.py`: **9 tests passed**, covering four status states,
  malformed/unknown IDs, HTTP responses, page/API delivery, detection thresholds
  and protected-path classification.
- `python3 scripts/check.py`: passed Python syntax, JSON syntax and sample
  contract consistency checks.
- Documentation links and guide coverage: checked during packaging.

The HTTP tests used temporary loopback ports. They initially hit the execution
sandbox restriction, then passed with permission to bind those local ports.
No browser visual test, AI evaluation, GitHub Actions execution, deployment,
security scan, live monitoring or real approval was performed.
