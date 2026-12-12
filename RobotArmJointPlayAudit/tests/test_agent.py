import unittest
from agent import audit


class RobotArmJointPlayAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"joint_play_deg": 100, "max_joint_play_deg": 10}))

    def test_ok(self):
        self.assertFalse(audit({"joint_play_deg": 5, "max_joint_play_deg": 10}))
