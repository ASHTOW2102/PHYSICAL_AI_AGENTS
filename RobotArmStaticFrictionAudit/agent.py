"""Flags manipulator joints whose static friction torque exceeds the level that impairs low-force tasks."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("static_friction_nm", 0)
    limit = resource.get("max_static_friction_nm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Static friction torque of {value} exceeds the configured limit of {limit}."})
    return findings
