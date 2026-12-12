import unittest
from agent import audit


class SuctionGripperVacuumLossAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"vacuum_loss_kpa": 100, "max_vacuum_loss_kpa": 10}))

    def test_ok(self):
        self.assertFalse(audit({"vacuum_loss_kpa": 5, "max_vacuum_loss_kpa": 10}))
