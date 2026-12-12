import unittest
from agent import audit


class WheelSlipRatioAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"slip_ratio_pct": 100, "max_slip_ratio_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"slip_ratio_pct": 5, "max_slip_ratio_pct": 10}))
