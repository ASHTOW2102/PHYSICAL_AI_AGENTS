"""Flags manipulator joints whose mechanical play exceeds the tolerance needed for repeatable positioning."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("joint_play_deg", 0)
    limit = resource.get("max_joint_play_deg")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Joint play of {value} exceeds the configured limit of {limit}."})
    return findings
