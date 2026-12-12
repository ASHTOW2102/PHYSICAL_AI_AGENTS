import unittest
from agent import audit


class RegenBrakingCurrentAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"regen_current_a": 100, "max_regen_current_a": 10}))

    def test_ok(self):
        self.assertFalse(audit({"regen_current_a": 5, "max_regen_current_a": 10}))
