import unittest
from agent import audit


class WirelessChargingMisalignmentAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"misalignment_mm": 100, "max_misalignment_mm": 10}))

    def test_ok(self):
        self.assertFalse(audit({"misalignment_mm": 5, "max_misalignment_mm": 10}))
