import unittest
from agent import audit


class ActuatorBacklashAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"backlash_deg": 100, "max_backlash_deg": 10}))

    def test_ok(self):
        self.assertFalse(audit({"backlash_deg": 5, "max_backlash_deg": 10}))
