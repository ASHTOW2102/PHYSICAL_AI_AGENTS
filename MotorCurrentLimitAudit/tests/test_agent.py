import unittest
from agent import audit


class MotorCurrentLimitAuditTests(unittest.TestCase):

    def test_over_continuous(self):
        self.assertTrue(audit({"sustained_current_a": 15, "continuous_current_limit_a": 10}))

    def test_ok(self):
        self.assertFalse(audit({"sustained_current_a": 5, "continuous_current_limit_a": 10}))
