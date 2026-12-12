"""Flags wheel or leg odometry whose accumulated drift exceeds the threshold requiring relocalization."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("odometry_drift_m", 0)
    limit = resource.get("max_odometry_drift_m")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Odometry drift of {value} exceeds the configured limit of {limit}."})
    return findings
