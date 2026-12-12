import unittest
from agent import audit


class RobotArmOvertravelAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"overtravel_deg": 100, "max_overtravel_deg": 10}))

    def test_ok(self):
        self.assertFalse(audit({"overtravel_deg": 5, "max_overtravel_deg": 10}))
