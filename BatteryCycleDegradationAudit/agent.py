"""Flags battery packs that have exceeded their manufacturer-rated charge cycle count."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("cycle_count", 0)
    limit = resource.get("max_rated_cycles")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Battery cycle count of {value} exceeds the configured limit of {limit}."})
    return findings
