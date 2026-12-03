"""Dependency-free syntax and sample-consistency checks; not a full linter/schema engine."""
from pathlib import Path
import json
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from services.claims_api.src.app import RECORDS, claim_status
from packages.claims_contract.status import STATUSES
for path in ROOT.rglob("*.py"):
    compile(path.read_text(), str(path), "exec")
for path in ROOT.rglob("*.json"):
    json.loads(path.read_text())
schema = json.loads((ROOT / "packages/claims_contract/schema.json").read_text())
assert set(schema["properties"]["status"]["enum"]) == set(STATUSES), "Schema/domain status mismatch"
for claim_id in RECORDS:
    assert set(claim_status(claim_id)) == set(schema["required"]), "Response fields mismatch"
print("Checks passed: Python syntax, JSON syntax and sample contract consistency.")
