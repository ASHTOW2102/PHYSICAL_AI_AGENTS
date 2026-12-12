import unittest
from agent import audit


class RobotArmCableSnagForceAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"snag_force_n": 100, "max_snag_force_n": 10}))

    def test_ok(self):
        self.assertFalse(audit({"snag_force_n": 5, "max_snag_force_n": 10}))
