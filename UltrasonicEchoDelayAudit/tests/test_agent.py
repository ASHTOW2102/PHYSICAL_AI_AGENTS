import unittest
from agent import audit


class UltrasonicEchoDelayAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"echo_delay_ms": 100, "max_echo_delay_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"echo_delay_ms": 5, "max_echo_delay_ms": 10}))
