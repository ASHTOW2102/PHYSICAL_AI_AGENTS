import unittest
from agent import audit


class GripperCycleWearAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"cycle_count": 100, "max_cycle_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"cycle_count": 5, "max_cycle_count": 10}))
