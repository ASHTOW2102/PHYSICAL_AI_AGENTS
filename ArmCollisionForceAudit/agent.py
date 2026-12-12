"""Flags manipulator collisions where the measured contact force exceeds the human-safe interaction limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("collision_force_n", 0)
    limit = resource.get("max_collision_force_n")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Collision force of {value} exceeds the configured limit of {limit}."})
    return findings
