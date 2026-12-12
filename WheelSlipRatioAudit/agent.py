"""Flags wheeled robots whose measured wheel slip ratio exceeds the safe traction threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("slip_ratio_pct", 0)
    limit = resource.get("max_slip_ratio_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Wheel slip ratio of {value} exceeds the configured limit of {limit}."})
    return findings
