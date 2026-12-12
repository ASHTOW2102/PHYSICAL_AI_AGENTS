"""Flags gripper finger surfaces worn beyond the percentage considered safe for reliable grasp friction."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("wear_pct", 0)
    limit = resource.get("max_wear_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Gripper finger wear of {value} exceeds the configured limit of {limit}."})
    return findings
