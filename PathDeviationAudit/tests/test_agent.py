import unittest
from agent import audit


class PathDeviationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"deviation_m": 100, "max_deviation_m": 10}))

    def test_ok(self):
        self.assertFalse(audit({"deviation_m": 5, "max_deviation_m": 10}))
