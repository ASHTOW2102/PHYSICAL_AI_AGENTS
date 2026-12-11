import unittest
from agent import audit


class JointEncoderDriftAuditTests(unittest.TestCase):

    def test_drift(self):
        self.assertTrue(audit({"drift_deg": 5, "max_tolerance_deg": 1}))

    def test_ok(self):
        self.assertFalse(audit({"drift_deg": 0.2, "max_tolerance_deg": 1, "last_calibration_timestamp": "2026-01-01"}))
