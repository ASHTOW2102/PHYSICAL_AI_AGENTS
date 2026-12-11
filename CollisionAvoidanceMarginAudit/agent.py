"""Flags planned motion trajectories whose minimum clearance to detected obstacles falls below the configured safety margin."""
from typing import Any


def audit(trajectory: dict) -> list[dict[str, str]]:
    findings = []
    clearance = trajectory.get("min_clearance_mm")
    margin = trajectory.get("required_margin_mm")
    if clearance is not None and margin and clearance < margin:
        findings.append({"severity": "critical", "issue": f"Minimum clearance {clearance}mm is below the required margin {margin}mm."})
    if trajectory.get("obstacle_dynamic") and not trajectory.get("replanning_enabled"):
        findings.append({"severity": "high", "issue": "Dynamic obstacle present but trajectory replanning is disabled."})
    return findings
