import unittest
from agent import audit


class CollisionAvoidanceMarginAuditTests(unittest.TestCase):

    def test_insufficient_clearance(self):
        self.assertTrue(audit({"min_clearance_mm": 5, "required_margin_mm": 50}))

    def test_ok(self):
        self.assertFalse(audit({"min_clearance_mm": 100, "required_margin_mm": 50, "obstacle_dynamic": False}))
