import unittest
from agent import audit


class StepperMissedStepAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"missed_steps": 100, "max_missed_steps": 10}))

    def test_ok(self):
        self.assertFalse(audit({"missed_steps": 5, "max_missed_steps": 10}))
