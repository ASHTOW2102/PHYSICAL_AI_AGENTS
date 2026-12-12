import unittest
from agent import audit


class RobotArmPayloadOscillationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"oscillation_amplitude_mm": 100, "max_oscillation_amplitude_mm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"oscillation_amplitude_mm": 5, "max_oscillation_amplitude_mm": 10}))
