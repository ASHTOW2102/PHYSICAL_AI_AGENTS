"""Flags end-effector trajectories that plan or execute motion outside the robot's validated safe workspace envelope."""
from typing import Any


def audit(motion: dict) -> list[dict[str, str]]:
    findings = []
    if motion.get("end_effector_outside_envelope"):
        findings.append({"severity": "critical", "issue": "End-effector position is outside the validated safe workspace envelope."})
    margin_mm = motion.get("distance_to_boundary_mm")
    if margin_mm is not None and margin_mm < motion.get("min_safe_margin_mm", 0):
        findings.append({"severity": "high", "issue": f"Distance to workspace boundary ({margin_mm}mm) is below the safe margin."})
    return findings
