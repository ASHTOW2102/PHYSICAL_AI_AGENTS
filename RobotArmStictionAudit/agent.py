"""Flags manipulator joints whose static friction (stiction) exceeds the level that degrades fine force control."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("stiction_nm", 0)
    limit = resource.get("max_stiction_nm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Joint stiction of {value} exceeds the configured limit of {limit}."})
    return findings
