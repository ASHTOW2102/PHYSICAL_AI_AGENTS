"""Flags thermal imaging readings on the robot body exceeding the safe hotspot temperature."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("hotspot_temp_c", 0)
    limit = resource.get("max_hotspot_temp_c")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Hotspot temperature of {value} exceeds the configured limit of {limit}."})
    return findings
