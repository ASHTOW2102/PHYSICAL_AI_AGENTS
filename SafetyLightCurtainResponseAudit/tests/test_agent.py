import unittest
from agent import audit


class SafetyLightCurtainResponseAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"response_ms": 100, "max_response_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"response_ms": 5, "max_response_ms": 10}))
