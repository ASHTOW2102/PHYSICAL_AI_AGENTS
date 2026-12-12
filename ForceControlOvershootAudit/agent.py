"""Flags force-controlled manipulation tasks whose commanded force overshoots the setpoint beyond a safe margin."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("overshoot_pct", 0)
    limit = resource.get("max_overshoot_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Force control overshoot of {value} exceeds the configured limit of {limit}."})
    return findings
