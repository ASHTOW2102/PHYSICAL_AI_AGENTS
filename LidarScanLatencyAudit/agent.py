"""Flags LIDAR scan pipelines whose end-to-end latency exceeds the real-time safety budget."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("scan_latency_ms", 0)
    limit = resource.get("max_scan_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"LIDAR scan latency of {value} exceeds the configured limit of {limit}."})
    return findings
