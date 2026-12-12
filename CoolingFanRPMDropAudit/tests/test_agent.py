import unittest
from agent import audit


class CoolingFanRPMDropAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"fan_rpm_drop_pct": 100, "max_fan_rpm_drop_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"fan_rpm_drop_pct": 5, "max_fan_rpm_drop_pct": 10}))
