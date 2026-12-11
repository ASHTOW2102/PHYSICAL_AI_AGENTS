import unittest
from agent import audit


class KinematicSingularityProximityAuditTests(unittest.TestCase):

    def test_near_singularity(self):
        self.assertTrue(audit({"manipulability_index": 0.01, "singularity_threshold": 0.05}))

    def test_ok(self):
        self.assertFalse(audit({"manipulability_index": 0.5, "singularity_threshold": 0.05}))
