import unittest
from agent import audit


class EncoderResolutionMismatchAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"resolution_error_pct": 100, "max_resolution_error_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"resolution_error_pct": 5, "max_resolution_error_pct": 10}))
