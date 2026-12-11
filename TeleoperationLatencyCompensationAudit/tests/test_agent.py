import unittest
from agent import audit


class TeleoperationLatencyCompensationAuditTests(unittest.TestCase):

    def test_high_latency_uncompensated(self):
        self.assertTrue(audit({"round_trip_latency_ms": 400, "safe_reaction_margin_ms": 200, "predictive_compensation_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"round_trip_latency_ms": 100, "safe_reaction_margin_ms": 200, "predictive_compensation_enabled": False}))
