import unittest
from agent import audit


class ConveyorBeltOverspeedAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"belt_speed_m_s": 100, "max_belt_speed_m_s": 10}))

    def test_ok(self):
        self.assertFalse(audit({"belt_speed_m_s": 5, "max_belt_speed_m_s": 10}))
