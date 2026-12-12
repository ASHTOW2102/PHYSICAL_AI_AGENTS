import unittest
from agent import audit


class RobotArmStaticFrictionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"static_friction_nm": 100, "max_static_friction_nm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"static_friction_nm": 5, "max_static_friction_nm": 10}))
