"""Flags proximity sensor arrays whose combined blind spot exceeds the safe coverage gap."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("blind_spot_deg", 0)
    limit = resource.get("max_blind_spot_deg")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Proximity sensor blind spot of {value} exceeds the configured limit of {limit}."})
    return findings
