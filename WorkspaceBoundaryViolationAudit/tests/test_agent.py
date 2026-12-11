import unittest
from agent import audit


class WorkspaceBoundaryViolationAuditTests(unittest.TestCase):

    def test_outside_envelope(self):
        self.assertTrue(audit({"end_effector_outside_envelope": True}))

    def test_ok(self):
        self.assertFalse(audit({"end_effector_outside_envelope": False, "distance_to_boundary_mm": 100, "min_safe_margin_mm": 20}))
