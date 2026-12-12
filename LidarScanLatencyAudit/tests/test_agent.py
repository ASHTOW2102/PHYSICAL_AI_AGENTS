import unittest
from agent import audit


class LidarScanLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"scan_latency_ms": 100, "max_scan_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"scan_latency_ms": 5, "max_scan_latency_ms": 10}))
