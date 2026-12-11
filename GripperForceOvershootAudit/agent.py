"""Flags gripper grasp force commands that overshoot the force required to hold an object, risking damage to fragile payloads."""
from typing import Any


def audit(grasp: dict) -> list[dict[str, str]]:
    findings = []
    applied = grasp.get("applied_force_n", 0)
    required = grasp.get("required_force_n", 0)
    fragile = grasp.get("object_fragile", False)
    if required and applied > required * 2:
        findings.append({"severity": "high", "issue": f"Applied grasp force {applied}N is more than double the required {required}N."})
    if fragile and applied > grasp.get("fragile_force_ceiling_n", float("inf")):
        findings.append({"severity": "critical", "issue": "Applied force exceeds the safe ceiling for a fragile object."})
    return findings
