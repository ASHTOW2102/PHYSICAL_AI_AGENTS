import unittest
from agent import audit


class CameraFrameDropRateAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"frame_drop_rate_pct": 100, "max_frame_drop_rate_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"frame_drop_rate_pct": 5, "max_frame_drop_rate_pct": 10}))
