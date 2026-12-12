"""Flags end-effector payload oscillation after a move whose amplitude exceeds the settling tolerance."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("oscillation_amplitude_mm", 0)
    limit = resource.get("max_oscillation_amplitude_mm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Payload oscillation amplitude of {value} exceeds the configured limit of {limit}."})
    return findings
