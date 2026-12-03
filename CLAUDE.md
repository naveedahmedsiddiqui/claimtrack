# ClaimTrack
One product: static web UI + Python claims API + shared status contract.
Read intent/CT-001-status-self-service/{intent,spec,plan}.md for this change.
## Commands
- python3 scripts/dev.py: opens a local server on 127.0.0.1:8080.
- python3 scripts/test.py: exits 0 only if every automated test passes.
- python3 scripts/check.py: compile-checks Python and validates sample records.
## Conventions
Use the Python standard library. No runtime dependencies.
The domain vocabulary lives in packages/claims_contract/status.py.
Use textContent for untrusted UI values. No real customer data in this demo.
## Done
Run test.py and check.py. Report actual results and outstanding manual checks.
Never describe a sample approval, scan, or eval as a real execution.
