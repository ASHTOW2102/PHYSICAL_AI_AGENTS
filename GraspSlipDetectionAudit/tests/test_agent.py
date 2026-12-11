import unittest
from agent import audit


class GraspSlipDetectionAuditTests(unittest.TestCase):

    def test_no_slip_detection(self):
        self.assertTrue(audit({"slip_detection_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"slip_detection_enabled": True, "slip_response_time_ms": 10, "max_safe_response_ms": 50}))
