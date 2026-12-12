import unittest
from agent import audit


class PneumaticLeakRateAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"leak_rate_kpa_s": 100, "max_leak_rate_kpa_s": 10}))

    def test_ok(self):
        self.assertFalse(audit({"leak_rate_kpa_s": 5, "max_leak_rate_kpa_s": 10}))
