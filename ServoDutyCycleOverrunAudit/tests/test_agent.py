import unittest
from agent import audit


class ServoDutyCycleOverrunAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"duty_cycle_pct": 100, "max_duty_cycle_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"duty_cycle_pct": 5, "max_duty_cycle_pct": 10}))
