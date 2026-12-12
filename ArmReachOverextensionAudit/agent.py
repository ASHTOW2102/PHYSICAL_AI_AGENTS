"""Flags manipulator commands that extend the arm beyond its mechanically rated reach."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("reach_m", 0)
    limit = resource.get("max_reach_m")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Arm reach of {value} exceeds the configured limit of {limit}."})
    return findings
