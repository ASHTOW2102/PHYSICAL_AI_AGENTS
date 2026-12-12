import unittest
from agent import audit


class ArmCollisionForceAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"collision_force_n": 100, "max_collision_force_n": 10}))

    def test_ok(self):
        self.assertFalse(audit({"collision_force_n": 5, "max_collision_force_n": 10}))
