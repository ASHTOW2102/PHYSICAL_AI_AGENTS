"""Flags autonomous charging dock approaches whose alignment error exceeds the tolerance for a safe connection."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("alignment_error_mm", 0)
    limit = resource.get("max_alignment_error_mm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Charging dock alignment error of {value} exceeds the configured limit of {limit}."})
    return findings
