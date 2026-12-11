"""Flags emergency stop circuits whose measured actuation latency exceeds the certified safety response time."""
from typing import Any


def audit(estop: dict) -> list[dict[str, str]]:
    findings = []
    latency = estop.get("measured_latency_ms", 0)
    certified = estop.get("certified_max_latency_ms")
    if certified and latency > certified:
        findings.append({"severity": "critical", "issue": f"E-stop latency {latency}ms exceeds certified maximum {certified}ms."})
    if not estop.get("hardware_interlock"):
        findings.append({"severity": "high", "issue": "E-stop relies on software only, with no hardware interlock."})
    return findings
