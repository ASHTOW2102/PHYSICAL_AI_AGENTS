"""Flags motors generating back-EMF above the level the drive electronics are rated to absorb."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("back_emf_v", 0)
    limit = resource.get("max_back_emf_v")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Back-EMF voltage of {value} exceeds the configured limit of {limit}."})
    return findings
