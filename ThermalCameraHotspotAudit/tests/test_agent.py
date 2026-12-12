import unittest
from agent import audit


class ThermalCameraHotspotAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"hotspot_temp_c": 100, "max_hotspot_temp_c": 10}))

    def test_ok(self):
        self.assertFalse(audit({"hotspot_temp_c": 5, "max_hotspot_temp_c": 10}))
