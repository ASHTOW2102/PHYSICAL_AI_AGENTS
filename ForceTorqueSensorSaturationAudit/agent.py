"""Flags wrist force-torque sensors reporting values at or near their saturation limit during contact tasks, where readings become unreliable."""
from typing import Any


def audit(sensor: dict) -> list[dict[str, str]]:
    findings = []
    reading = max(abs(sensor.get("force_n", 0)), abs(sensor.get("torque_nm", 0)))
    saturation = sensor.get("saturation_limit")
    if saturation and reading >= saturation * 0.95:
        findings.append({"severity": "high", "issue": "Sensor reading is at or near saturation; values may be unreliable."})
    return findings
