"""Flags wireless emergency-stop links experiencing signal dropouts beyond the count considered safe."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("dropout_count", 0)
    limit = resource.get("max_dropout_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Wireless e-stop dropout count of {value} exceeds the configured limit of {limit}."})
    return findings
