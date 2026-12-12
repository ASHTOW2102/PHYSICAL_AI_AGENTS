"""Flags robot wire harnesses that have exceeded their rated flex-fatigue cycle count."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("flex_cycle_count", 0)
    limit = resource.get("max_flex_cycle_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Flex cycle count of {value} exceeds the configured limit of {limit}."})
    return findings
