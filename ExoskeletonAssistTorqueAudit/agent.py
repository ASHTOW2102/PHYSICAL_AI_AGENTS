"""Flags exoskeleton assist actuators commanding torque above the wearer-safe limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("assist_torque_nm", 0)
    limit = resource.get("max_assist_torque_nm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Assist torque of {value} exceeds the configured limit of {limit}."})
    return findings
