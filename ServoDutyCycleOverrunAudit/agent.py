"""Flags servo motors sustaining a duty cycle above the manufacturer's rated continuous limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("duty_cycle_pct", 0)
    limit = resource.get("max_duty_cycle_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Servo duty cycle of {value} exceeds the configured limit of {limit}."})
    return findings
