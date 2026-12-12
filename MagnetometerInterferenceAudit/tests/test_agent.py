import unittest
from agent import audit


class MagnetometerInterferenceAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"interference_ut": 100, "max_interference_ut": 10}))

    def test_ok(self):
        self.assertFalse(audit({"interference_ut": 5, "max_interference_ut": 10}))
