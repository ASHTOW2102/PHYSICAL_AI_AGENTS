import unittest
from agent import audit


class HeadTrackingLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"tracking_latency_ms": 100, "max_tracking_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"tracking_latency_ms": 5, "max_tracking_latency_ms": 10}))
