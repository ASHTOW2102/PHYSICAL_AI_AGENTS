import unittest
from agent import audit


class FootContactPressureImbalanceAuditTests(unittest.TestCase):

    def test_imbalance(self):
        self.assertTrue(audit({"contact_pressures_n": [500, 5], "max_safe_imbalance_ratio": 5}))

    def test_ok(self):
        self.assertFalse(audit({"contact_pressures_n": [250, 240], "max_safe_imbalance_ratio": 5, "expected_all_contacts": True}))
