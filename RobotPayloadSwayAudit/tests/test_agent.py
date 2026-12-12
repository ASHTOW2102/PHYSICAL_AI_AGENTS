import unittest
from agent import audit


class RobotPayloadSwayAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"sway_amplitude_mm": 100, "max_sway_amplitude_mm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"sway_amplitude_mm": 5, "max_sway_amplitude_mm": 10}))
