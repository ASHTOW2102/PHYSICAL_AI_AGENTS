import unittest
from agent import audit


class GripperFingerWearAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"wear_pct": 100, "max_wear_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"wear_pct": 5, "max_wear_pct": 10}))
