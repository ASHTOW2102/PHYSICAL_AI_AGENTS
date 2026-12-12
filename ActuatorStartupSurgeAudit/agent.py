"""Flags actuator startup current surges exceeding the limit the power supply or fuse is rated for."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("surge_current_a", 0)
    limit = resource.get("max_surge_current_a")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Startup surge current of {value} exceeds the configured limit of {limit}."})
    return findings
