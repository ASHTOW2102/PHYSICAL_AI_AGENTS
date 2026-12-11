"""Flags joint position encoders whose readings have drifted from calibrated zero beyond a safe tolerance."""
from typing import Any


def audit(encoder: dict) -> list[dict[str, str]]:
    findings = []
    drift = abs(encoder.get("drift_deg", 0))
    tolerance = encoder.get("max_tolerance_deg")
    if tolerance and drift > tolerance:
        findings.append({"severity": "high", "issue": f"Encoder drift of {drift} degrees exceeds tolerance of {tolerance} degrees."})
    if not encoder.get("last_calibration_timestamp"):
        findings.append({"severity": "medium", "issue": "No calibration timestamp recorded for this encoder."})
    return findings
