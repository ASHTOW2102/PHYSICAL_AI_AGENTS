"""Flags onboard compute modules whose thermal interface resistance has increased enough to risk overheating."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("thermal_resistance_increase_pct", 0)
    limit = resource.get("max_thermal_resistance_increase_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Thermal resistance increase of {value} exceeds the configured limit of {limit}."})
    return findings
