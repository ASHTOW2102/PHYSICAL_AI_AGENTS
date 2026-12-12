"""Flags real-time control loops whose timing jitter exceeds the margin needed for stable closed-loop control."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("jitter_us", 0)
    limit = resource.get("max_jitter_us")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Control loop jitter of {value} exceeds the configured limit of {limit}."})
    return findings
