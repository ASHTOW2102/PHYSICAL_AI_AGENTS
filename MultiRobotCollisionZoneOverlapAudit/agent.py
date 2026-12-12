"""Flags shared workspace zones where multiple robots' planned motion volumes overlap beyond the safe margin."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("overlap_pct", 0)
    limit = resource.get("max_overlap_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Collision zone overlap of {value} exceeds the configured limit of {limit}."})
    return findings
