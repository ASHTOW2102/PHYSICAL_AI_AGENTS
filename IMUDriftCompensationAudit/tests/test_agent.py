import unittest
from agent import audit


class IMUDriftCompensationAuditTests(unittest.TestCase):

    def test_uncorrected_drift(self):
        self.assertTrue(audit({"drift_rate_deg_per_min": 2, "fusion_correction_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"drift_rate_deg_per_min": 2, "fusion_correction_enabled": True, "seconds_since_last_correction": 1, "max_correction_interval_s": 10}))
