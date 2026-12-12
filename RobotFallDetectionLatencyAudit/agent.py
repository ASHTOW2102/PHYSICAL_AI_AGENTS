"""Flags fall-detection routines whose response latency exceeds the window needed to trigger protective action."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("detection_latency_ms", 0)
    limit = resource.get("max_detection_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Fall detection latency of {value} exceeds the configured limit of {limit}."})
    return findings
