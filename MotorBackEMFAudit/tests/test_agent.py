import unittest
from agent import audit


class MotorBackEMFAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"back_emf_v": 100, "max_back_emf_v": 10}))

    def test_ok(self):
        self.assertFalse(audit({"back_emf_v": 5, "max_back_emf_v": 10}))
