"""Flags actuators running hot enough to trigger thermal throttling, which silently degrades commanded performance mid-task."""
from typing import Any


def audit(actuator: dict) -> list[dict[str, str]]:
    findings = []
    temp = actuator.get("winding_temp_c", 0)
    throttle_temp = actuator.get("throttle_threshold_c")
    if throttle_temp and temp >= throttle_temp:
        findings.append({"severity": "high", "issue": f"Winding temperature {temp}C has reached the throttle threshold {throttle_temp}C."})
    shutdown_temp = actuator.get("shutdown_threshold_c")
    if shutdown_temp and temp >= shutdown_temp * 0.9:
        findings.append({"severity": "medium", "issue": "Temperature is within 10% of the hard shutdown threshold."})
    return findings
