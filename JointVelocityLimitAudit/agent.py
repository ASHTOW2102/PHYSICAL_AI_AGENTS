"""Flags commanded joint velocities that exceed the safe operating limit, especially during human-proximate operation."""
from typing import Any


def audit(joint: dict) -> list[dict[str, str]]:
    findings = []
    velocity = abs(joint.get("commanded_velocity_deg_s", 0))
    limit = joint.get("velocity_limit_deg_s")
    if limit and velocity > limit:
        findings.append({"severity": "high", "issue": f"Commanded velocity {velocity} deg/s exceeds limit {limit} deg/s."})
    reduced_limit = joint.get("human_proximity_limit_deg_s")
    if joint.get("human_nearby") and reduced_limit and velocity > reduced_limit:
        findings.append({"severity": "critical", "issue": "Velocity exceeds the reduced limit required with a human nearby."})
    return findings
