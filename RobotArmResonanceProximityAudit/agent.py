"""Flags manipulator trajectories commanding frequencies too close to a structural resonance mode."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("resonance_proximity_pct", 0)
    limit = resource.get("max_resonance_proximity_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Resonance proximity of {value} exceeds the configured limit of {limit}."})
    return findings
