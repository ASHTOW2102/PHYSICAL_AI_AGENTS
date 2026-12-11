import unittest
from agent import audit


class GripperForceOvershootAuditTests(unittest.TestCase):

    def test_overshoot(self):
        self.assertTrue(audit({"applied_force_n": 50, "required_force_n": 10}))

    def test_ok(self):
        self.assertFalse(audit({"applied_force_n": 12, "required_force_n": 10, "object_fragile": False}))
