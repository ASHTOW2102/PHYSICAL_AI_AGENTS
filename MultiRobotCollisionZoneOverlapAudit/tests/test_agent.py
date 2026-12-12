import unittest
from agent import audit


class MultiRobotCollisionZoneOverlapAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"overlap_pct": 100, "max_overlap_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"overlap_pct": 5, "max_overlap_pct": 10}))
