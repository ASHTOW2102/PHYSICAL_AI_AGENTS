"""Flags motor drivers sustaining current draw above the continuous rating, risking winding damage even if instantaneous torque is within spec."""
from typing import Any


def audit(motor: dict) -> list[dict[str, str]]:
    findings = []
    current = motor.get("sustained_current_a", 0)
    continuous_limit = motor.get("continuous_current_limit_a")
    if continuous_limit and current > continuous_limit:
        findings.append({"severity": "high", "issue": f"Sustained current {current}A exceeds the continuous rating {continuous_limit}A."})
    peak_limit = motor.get("peak_current_limit_a")
    if peak_limit and motor.get("instantaneous_current_a", 0) > peak_limit:
        findings.append({"severity": "critical", "issue": "Instantaneous current exceeds the motor's peak current rating."})
    return findings
