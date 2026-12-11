import unittest
from agent import audit


class JointTorqueLimitAuditTests(unittest.TestCase):

    def test_over_limit(self):
        self.assertTrue(audit({"measured_torque_nm": 150, "rated_torque_limit_nm": 100}))

    def test_ok(self):
        self.assertFalse(audit({"measured_torque_nm": 50, "rated_torque_limit_nm": 100}))
