import unittest
from agent import audit


class ControlLoopJitterAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"jitter_us": 100, "max_jitter_us": 10}))

    def test_ok(self):
        self.assertFalse(audit({"jitter_us": 5, "max_jitter_us": 10}))
