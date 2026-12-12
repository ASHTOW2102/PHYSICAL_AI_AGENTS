import unittest
from agent import audit


class RobotNetworkPacketLossAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"packet_loss_pct": 100, "max_packet_loss_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"packet_loss_pct": 5, "max_packet_loss_pct": 10}))
