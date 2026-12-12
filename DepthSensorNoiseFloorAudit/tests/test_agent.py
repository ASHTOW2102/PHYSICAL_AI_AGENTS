import unittest
from agent import audit


class DepthSensorNoiseFloorAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"noise_floor_mm": 100, "max_noise_floor_mm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"noise_floor_mm": 5, "max_noise_floor_mm": 10}))
