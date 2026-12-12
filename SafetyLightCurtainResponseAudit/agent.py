"""Flags safety light curtains whose measured response time exceeds the certified maximum."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("response_ms", 0)
    limit = resource.get("max_response_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Light curtain response time of {value} exceeds the configured limit of {limit}."})
    return findings
