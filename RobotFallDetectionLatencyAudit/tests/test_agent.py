import unittest
from agent import audit


class RobotFallDetectionLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"detection_latency_ms": 100, "max_detection_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"detection_latency_ms": 5, "max_detection_latency_ms": 10}))
