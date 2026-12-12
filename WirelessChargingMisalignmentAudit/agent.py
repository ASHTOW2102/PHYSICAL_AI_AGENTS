"""Flags wireless charging docking attempts misaligned enough to drop charging efficiency below safe limits."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("misalignment_mm", 0)
    limit = resource.get("max_misalignment_mm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Charging coil misalignment of {value} exceeds the configured limit of {limit}."})
    return findings
