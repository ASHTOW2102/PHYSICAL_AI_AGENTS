"""Flags IMU-based orientation estimators where accumulated drift is not being corrected by a complementary sensor fusion source."""
from typing import Any


def audit(imu: dict) -> list[dict[str, str]]:
    findings = []
    drift_rate = imu.get("drift_rate_deg_per_min", 0)
    if drift_rate > 0 and not imu.get("fusion_correction_enabled"):
        findings.append({"severity": "high", "issue": f"IMU drifts at {drift_rate} deg/min with no fusion correction (e.g. vision or encoders) enabled."})
    time_since_correction = imu.get("seconds_since_last_correction", 0)
    if time_since_correction > imu.get("max_correction_interval_s", float("inf")):
        findings.append({"severity": "medium", "issue": "Time since last orientation correction exceeds the configured interval."})
    return findings
