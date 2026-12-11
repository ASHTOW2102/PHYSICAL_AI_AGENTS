"""Flags battery-powered robots operating close to under-voltage brownout thresholds, which can cause mid-motion shutdowns."""
from typing import Any


def audit(battery: dict) -> list[dict[str, str]]:
    findings = []
    voltage = battery.get("voltage_v", 0)
    brownout = battery.get("brownout_threshold_v")
    if brownout and voltage <= brownout * 1.1:
        findings.append({"severity": "critical", "issue": f"Voltage {voltage}V is within 10% of the brownout threshold {brownout}V."})
    if battery.get("under_load") and battery.get("sag_v", 0) > battery.get("max_safe_sag_v", float("inf")):
        findings.append({"severity": "high", "issue": "Voltage sag under load exceeds the safe limit."})
    return findings
