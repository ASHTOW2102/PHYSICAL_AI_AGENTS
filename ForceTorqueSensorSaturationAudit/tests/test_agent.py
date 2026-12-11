import unittest
from agent import audit


class ForceTorqueSensorSaturationAuditTests(unittest.TestCase):

    def test_near_saturation(self):
        self.assertTrue(audit({"force_n": 98, "torque_nm": 5, "saturation_limit": 100}))

    def test_ok(self):
        self.assertFalse(audit({"force_n": 20, "torque_nm": 5, "saturation_limit": 100}))
