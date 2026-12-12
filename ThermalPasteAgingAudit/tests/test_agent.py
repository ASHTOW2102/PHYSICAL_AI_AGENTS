import unittest
from agent import audit


class ThermalPasteAgingAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"thermal_resistance_increase_pct": 100, "max_thermal_resistance_increase_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"thermal_resistance_increase_pct": 5, "max_thermal_resistance_increase_pct": 10}))
