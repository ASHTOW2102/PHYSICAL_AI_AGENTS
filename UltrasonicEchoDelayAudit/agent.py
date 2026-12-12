"""Flags ultrasonic ranging sensors whose echo delay exceeds the threshold for reliable obstacle detection."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("echo_delay_ms", 0)
    limit = resource.get("max_echo_delay_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Ultrasonic echo delay of {value} exceeds the configured limit of {limit}."})
    return findings
