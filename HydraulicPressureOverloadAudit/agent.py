"""Flags hydraulic actuator circuits running above their rated pressure limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("pressure_bar", 0)
    limit = resource.get("max_pressure_bar")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Hydraulic pressure of {value} exceeds the configured limit of {limit}."})
    return findings
