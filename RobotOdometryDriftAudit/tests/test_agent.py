import unittest
from agent import audit


class RobotOdometryDriftAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"odometry_drift_m": 100, "max_odometry_drift_m": 10}))

    def test_ok(self):
        self.assertFalse(audit({"odometry_drift_m": 5, "max_odometry_drift_m": 10}))
