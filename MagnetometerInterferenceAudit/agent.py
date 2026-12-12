"""Flags magnetometers reading magnetic interference above the level that corrupts heading estimates."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("interference_ut", 0)
    limit = resource.get("max_interference_ut")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Magnetometer interference of {value} exceeds the configured limit of {limit}."})
    return findings
