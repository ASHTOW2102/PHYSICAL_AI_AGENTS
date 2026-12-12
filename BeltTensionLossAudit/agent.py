"""Flags drive belts that have lost more tension than the safe operating margin allows."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("tension_loss_pct", 0)
    limit = resource.get("max_tension_loss_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Belt tension loss of {value} exceeds the configured limit of {limit}."})
    return findings
