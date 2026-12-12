import unittest
from agent import audit


class ArmReachOverextensionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"reach_m": 100, "max_reach_m": 10}))

    def test_ok(self):
        self.assertFalse(audit({"reach_m": 5, "max_reach_m": 10}))
