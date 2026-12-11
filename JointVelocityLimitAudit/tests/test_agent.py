import unittest
from agent import audit


class JointVelocityLimitAuditTests(unittest.TestCase):

    def test_over_limit(self):
        self.assertTrue(audit({"commanded_velocity_deg_s": 200, "velocity_limit_deg_s": 120}))

    def test_ok(self):
        self.assertFalse(audit({"commanded_velocity_deg_s": 50, "velocity_limit_deg_s": 120, "human_nearby": False}))
