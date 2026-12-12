"""Flags onboard cable routing experiencing snag forces during motion that exceed the safe tension limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("snag_force_n", 0)
    limit = resource.get("max_snag_force_n")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Cable snag force of {value} exceeds the configured limit of {limit}."})
    return findings
