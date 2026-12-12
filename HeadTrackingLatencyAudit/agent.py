"""Flags head or gaze tracking subsystems whose latency exceeds the threshold needed for stable visual servoing."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("tracking_latency_ms", 0)
    limit = resource.get("max_tracking_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Head tracking latency of {value} exceeds the configured limit of {limit}."})
    return findings
