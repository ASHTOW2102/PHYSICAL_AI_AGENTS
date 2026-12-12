"""Flags pneumatic actuator circuits leaking pressure faster than the safe operating rate."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("leak_rate_kpa_s", 0)
    limit = resource.get("max_leak_rate_kpa_s")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Pneumatic leak rate of {value} exceeds the configured limit of {limit}."})
    return findings
