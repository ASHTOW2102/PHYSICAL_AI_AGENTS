import unittest
from agent import audit


class SensorFusionLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"fusion_latency_ms": 100, "max_fusion_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"fusion_latency_ms": 5, "max_fusion_latency_ms": 10}))
