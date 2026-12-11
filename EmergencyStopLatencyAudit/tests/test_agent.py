import unittest
from agent import audit


class EmergencyStopLatencyAuditTests(unittest.TestCase):

    def test_slow_estop(self):
        self.assertTrue(audit({"measured_latency_ms": 200, "certified_max_latency_ms": 100}))

    def test_ok(self):
        self.assertFalse(audit({"measured_latency_ms": 20, "certified_max_latency_ms": 100, "hardware_interlock": True}))
