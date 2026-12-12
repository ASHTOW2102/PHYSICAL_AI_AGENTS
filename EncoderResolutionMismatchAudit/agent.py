"""Flags joint encoders whose effective resolution error exceeds the tolerance required by the control loop."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("resolution_error_pct", 0)
    limit = resource.get("max_resolution_error_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Encoder resolution error of {value} exceeds the configured limit of {limit}."})
    return findings
