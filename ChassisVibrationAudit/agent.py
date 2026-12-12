"""Flags chassis-mounted sensors measuring vibration beyond the level considered safe for onboard electronics."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("vibration_g", 0)
    limit = resource.get("max_vibration_g")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Chassis vibration of {value} exceeds the configured limit of {limit}."})
    return findings
