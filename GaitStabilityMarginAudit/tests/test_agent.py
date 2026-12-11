import unittest
from agent import audit


class GaitStabilityMarginAuditTests(unittest.TestCase):

    def test_zmp_outside(self):
        self.assertTrue(audit({"zmp_margin_mm": -5}))

    def test_ok(self):
        self.assertFalse(audit({"zmp_margin_mm": 40}))
