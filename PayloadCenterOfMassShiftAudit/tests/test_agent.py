import unittest
from agent import audit


class PayloadCenterOfMassShiftAuditTests(unittest.TestCase):

    def test_com_shift(self):
        self.assertTrue(audit({"com_shift_mm": 80, "max_safe_shift_mm": 30}))

    def test_ok(self):
        self.assertFalse(audit({"com_shift_mm": 10, "max_safe_shift_mm": 30, "mass_kg": 2, "rated_payload_kg": 5}))
