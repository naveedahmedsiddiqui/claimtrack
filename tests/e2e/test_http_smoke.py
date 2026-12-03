"""HTTP delivery smoke test only; does NOT execute JavaScript in a browser."""
import unittest
from urllib.request import urlopen
from tests.integration.test_http import running

class DeliverySmokeTests(unittest.TestCase):
    def test_page_and_endpoint_are_reachable(self):
        with running() as base:
            with urlopen(base, timeout=3) as response:
                html = response.read().decode()
                self.assertIn('id="lookup"', html)
                self.assertIn("/api/claims/", html)
            with urlopen(base + "/api/claims/CLM-1004", timeout=3) as response:
                self.assertIn(b'"paid"', response.read())
