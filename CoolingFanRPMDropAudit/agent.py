"""Flags cooling fans whose RPM has dropped enough to risk thermal runaway in enclosed electronics."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("fan_rpm_drop_pct", 0)
    limit = resource.get("max_fan_rpm_drop_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Fan RPM drop of {value} exceeds the configured limit of {limit}."})
    return findings
