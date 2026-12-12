import unittest
from agent import audit


class BeltTensionLossAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"tension_loss_pct": 100, "max_tension_loss_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"tension_loss_pct": 5, "max_tension_loss_pct": 10}))
