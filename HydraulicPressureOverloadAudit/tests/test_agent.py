import unittest
from agent import audit


class HydraulicPressureOverloadAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"pressure_bar": 100, "max_pressure_bar": 10}))

    def test_ok(self):
        self.assertFalse(audit({"pressure_bar": 5, "max_pressure_bar": 10}))
