"""Flags carried payloads swaying with an amplitude that threatens manipulator or mobile base stability."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("sway_amplitude_mm", 0)
    limit = resource.get("max_sway_amplitude_mm")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Payload sway amplitude of {value} exceeds the configured limit of {limit}."})
    return findings
