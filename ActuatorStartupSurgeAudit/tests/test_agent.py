import unittest
from agent import audit


class ActuatorStartupSurgeAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"surge_current_a": 100, "max_surge_current_a": 10}))

    def test_ok(self):
        self.assertFalse(audit({"surge_current_a": 5, "max_surge_current_a": 10}))
