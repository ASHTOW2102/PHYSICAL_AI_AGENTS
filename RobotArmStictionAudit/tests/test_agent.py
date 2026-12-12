import unittest
from agent import audit


class RobotArmStictionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"stiction_nm": 100, "max_stiction_nm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"stiction_nm": 5, "max_stiction_nm": 10}))
