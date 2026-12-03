import math
import unittest
from operations.monitoring.detect import tier

class DetectionTests(unittest.TestCase):
    def test_tiers(self):
        for value, expected in ((0, 0), (10, 0), (12, 1), (14, 2), (16, 3), (20, 3)):
            with self.subTest(value=value):
                self.assertEqual(tier(value, 10, 2), expected)

    def test_invalid_baselines(self):
        for args in ((1, 1, 0), (1, 1, -1), (math.nan, 1, 1), (1, math.inf, 1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                tier(*args)
