import unittest
from agent import audit


class RobotJointLubricantDegradationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"viscosity_drop_pct": 100, "max_viscosity_drop_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"viscosity_drop_pct": 5, "max_viscosity_drop_pct": 10}))
