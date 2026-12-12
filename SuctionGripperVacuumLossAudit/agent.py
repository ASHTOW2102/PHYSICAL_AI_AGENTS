"""Flags vacuum gripper circuits losing more suction pressure than the safe hold margin allows."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("vacuum_loss_kpa", 0)
    limit = resource.get("max_vacuum_loss_kpa")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Vacuum loss of {value} exceeds the configured limit of {limit}."})
    return findings
