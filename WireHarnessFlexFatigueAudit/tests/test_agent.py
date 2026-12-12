import unittest
from agent import audit


class WireHarnessFlexFatigueAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"flex_cycle_count": 100, "max_flex_cycle_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"flex_cycle_count": 5, "max_flex_cycle_count": 10}))
