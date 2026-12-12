"""Flags multi-sensor fusion pipelines whose output latency exceeds the control loop's real-time budget."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("fusion_latency_ms", 0)
    limit = resource.get("max_fusion_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Sensor fusion latency of {value} exceeds the configured limit of {limit}."})
    return findings
