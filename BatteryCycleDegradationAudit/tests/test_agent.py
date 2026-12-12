import unittest
from agent import audit


class BatteryCycleDegradationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"cycle_count": 100, "max_rated_cycles": 10}))

    def test_ok(self):
        self.assertFalse(audit({"cycle_count": 5, "max_rated_cycles": 10}))
