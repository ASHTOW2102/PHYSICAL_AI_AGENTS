"""Flags regenerative braking circuits returning current above the battery's safe charge-acceptance limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("regen_current_a", 0)
    limit = resource.get("max_regen_current_a")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Regenerative braking current of {value} exceeds the configured limit of {limit}."})
    return findings
