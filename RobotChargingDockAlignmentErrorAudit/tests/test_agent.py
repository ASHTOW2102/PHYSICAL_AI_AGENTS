import unittest
from agent import audit


class RobotChargingDockAlignmentErrorAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"alignment_error_mm": 100, "max_alignment_error_mm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"alignment_error_mm": 5, "max_alignment_error_mm": 10}))
