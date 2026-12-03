from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
suite = unittest.TestSuite()
for folder in ("services/claims_api/tests", "tests/integration", "tests/e2e", "operations/monitoring/tests", "tests/guardrails"):
    suite.addTests(unittest.defaultTestLoader.discover(str(ROOT / folder), top_level_dir=str(ROOT)))
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
