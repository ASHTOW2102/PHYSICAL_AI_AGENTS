import unittest
from agent import audit


class ExoskeletonAssistTorqueAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"assist_torque_nm": 100, "max_assist_torque_nm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"assist_torque_nm": 5, "max_assist_torque_nm": 10}))
