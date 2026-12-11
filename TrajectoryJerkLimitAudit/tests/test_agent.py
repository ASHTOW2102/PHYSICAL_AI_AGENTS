import unittest
from agent import audit


class TrajectoryJerkLimitAuditTests(unittest.TestCase):

    def test_jerk_spike(self):
        self.assertTrue(audit({"peak_jerk": 50, "jerk_limit": 20}))

    def test_ok(self):
        self.assertFalse(audit({"peak_jerk": 5, "jerk_limit": 20, "carries_fragile_payload": False}))
