import unittest
from agent import audit


class ForceControlOvershootAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"overshoot_pct": 100, "max_overshoot_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"overshoot_pct": 5, "max_overshoot_pct": 10}))
