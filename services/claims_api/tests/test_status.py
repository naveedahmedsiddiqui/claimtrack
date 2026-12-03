import unittest
from services.claims_api.src.app import claim_status
from packages.claims_contract.status import STATUSES

class StatusTests(unittest.TestCase):
    def test_all_states(self):
        for i, state in enumerate(STATUSES, 1001):
            with self.subTest(state=state):
                actual = claim_status(f"CLM-{i}")
                self.assertEqual(actual["status"], state)
                self.assertEqual(actual["next_step"], STATUSES[state][1])

    def test_unknown_id(self):
        with self.assertRaises(KeyError):
            claim_status("CLM-9999")

    def test_malformed_ids(self):
        for value in ("", "../../etc/passwd", "CLM-1001<script>", "CLM-١٠٠١", "clm-1001"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                claim_status(value)
