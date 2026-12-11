"""Flags manipulation tasks where an unmodeled payload shifts the robot's center of mass enough to threaten stability margins."""
from typing import Any


def audit(payload: dict) -> list[dict[str, str]]:
    findings = []
    shift = payload.get("com_shift_mm", 0)
    max_shift = payload.get("max_safe_shift_mm")
    if max_shift and shift > max_shift:
        findings.append({"severity": "high", "issue": f"Center-of-mass shift of {shift}mm exceeds the safe limit {max_shift}mm."})
    if payload.get("mass_kg", 0) > payload.get("rated_payload_kg", float("inf")):
        findings.append({"severity": "critical", "issue": "Payload mass exceeds the rated payload capacity."})
    return findings
