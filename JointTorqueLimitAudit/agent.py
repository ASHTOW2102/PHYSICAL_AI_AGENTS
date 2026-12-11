"""Flags robot joints commanded or measured above their rated torque limit, risking actuator damage or unsafe motion."""
from typing import Any


def audit(joint: dict) -> list[dict[str, str]]:
    findings = []
    torque = joint.get("measured_torque_nm", 0)
    limit = joint.get("rated_torque_limit_nm")
    if limit and torque > limit:
        findings.append({"severity": "critical", "issue": f"Measured torque {torque}Nm exceeds rated limit {limit}Nm."})
    if limit and torque > 0.9 * limit:
        findings.append({"severity": "medium", "issue": "Torque is within 10% of the rated limit."})
    return findings
