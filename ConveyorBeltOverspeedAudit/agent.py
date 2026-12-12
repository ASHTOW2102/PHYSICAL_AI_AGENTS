"""Flags conveyor systems running faster than the rated safe belt speed."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("belt_speed_m_s", 0)
    limit = resource.get("max_belt_speed_m_s")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Conveyor belt speed of {value} exceeds the configured limit of {limit}."})
    return findings
