import unittest
from agent import audit


class ActuatorThermalThrottleAuditTests(unittest.TestCase):

    def test_throttling(self):
        self.assertTrue(audit({"winding_temp_c": 95, "throttle_threshold_c": 90}))

    def test_ok(self):
        self.assertFalse(audit({"winding_temp_c": 50, "throttle_threshold_c": 90, "shutdown_threshold_c": 120}))
