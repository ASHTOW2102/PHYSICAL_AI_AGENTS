"""Flags grippers that have exceeded their rated actuation cycle count without inspection."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("cycle_count", 0)
    limit = resource.get("max_cycle_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Gripper cycle count of {value} exceeds the configured limit of {limit}."})
    return findings
