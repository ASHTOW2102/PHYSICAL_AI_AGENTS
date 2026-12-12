"""Flags navigation controllers whose lateral deviation from the planned path exceeds the safety margin."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("deviation_m", 0)
    limit = resource.get("max_deviation_m")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Path deviation of {value} exceeds the configured limit of {limit}."})
    return findings
