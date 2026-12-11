"""Flags manipulator trajectories passing close to kinematic singularities, where joint velocities can spike unpredictably."""
from typing import Any


def audit(configuration: dict) -> list[dict[str, str]]:
    findings = []
    manipulability = configuration.get("manipulability_index")
    threshold = configuration.get("singularity_threshold")
    if manipulability is not None and threshold is not None and manipulability < threshold:
        findings.append({"severity": "high", "issue": f"Manipulability index {manipulability} is below the singularity threshold {threshold}."})
    return findings
