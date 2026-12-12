import unittest
from agent import audit


class ProximitySensorBlindSpotAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"blind_spot_deg": 100, "max_blind_spot_deg": 10}))

    def test_ok(self):
        self.assertFalse(audit({"blind_spot_deg": 5, "max_blind_spot_deg": 10}))
