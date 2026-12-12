"""Flags geared actuators whose measured backlash exceeds the tolerance needed for precise positioning."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("backlash_deg", 0)
    limit = resource.get("max_backlash_deg")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Actuator backlash of {value} exceeds the configured limit of {limit}."})
    return findings
