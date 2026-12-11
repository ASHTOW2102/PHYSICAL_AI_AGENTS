import unittest
from agent import audit


class BatteryUnderVoltageBrownoutAuditTests(unittest.TestCase):

    def test_near_brownout(self):
        self.assertTrue(audit({"voltage_v": 21, "brownout_threshold_v": 20}))

    def test_ok(self):
        self.assertFalse(audit({"voltage_v": 28, "brownout_threshold_v": 20}))
