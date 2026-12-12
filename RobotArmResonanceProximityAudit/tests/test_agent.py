import unittest
from agent import audit


class RobotArmResonanceProximityAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"resonance_proximity_pct": 100, "max_resonance_proximity_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"resonance_proximity_pct": 5, "max_resonance_proximity_pct": 10}))
