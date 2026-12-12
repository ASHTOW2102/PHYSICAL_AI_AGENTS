"""Flags depth sensors whose measurement noise floor exceeds the level safe for precision manipulation."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("noise_floor_mm", 0)
    limit = resource.get("max_noise_floor_mm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Depth sensor noise floor of {value} exceeds the configured limit of {limit}."})
    return findings
