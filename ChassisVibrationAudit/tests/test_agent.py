import unittest
from agent import audit


class ChassisVibrationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"vibration_g": 100, "max_vibration_g": 10}))

    def test_ok(self):
        self.assertFalse(audit({"vibration_g": 5, "max_vibration_g": 10}))
