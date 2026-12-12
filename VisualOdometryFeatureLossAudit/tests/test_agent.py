import unittest
from agent import audit


class VisualOdometryFeatureLossAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"feature_loss_pct": 100, "max_feature_loss_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"feature_loss_pct": 5, "max_feature_loss_pct": 10}))
