"""Flags stepper motor drives accumulating missed steps beyond the threshold that causes positional drift."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("missed_steps", 0)
    limit = resource.get("max_missed_steps")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Missed step count of {value} exceeds the configured limit of {limit}."})
    return findings
