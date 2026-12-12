import unittest
from agent import audit


class GyroscopeBiasDriftAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"bias_drift_deg_hr": 100, "max_bias_drift_deg_hr": 10}))

    def test_ok(self):
        self.assertFalse(audit({"bias_drift_deg_hr": 5, "max_bias_drift_deg_hr": 10}))
