import unittest
from agent import audit


class BalanceRecoveryTimeoutAuditTests(unittest.TestCase):

    def test_timeout(self):
        self.assertTrue(audit({"recovery_time_ms": 900, "max_safe_recovery_ms": 500, "recovered": True}))

    def test_ok(self):
        self.assertFalse(audit({"recovery_time_ms": 200, "max_safe_recovery_ms": 500, "recovered": True}))
