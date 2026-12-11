"""Flags balance recovery controllers that take longer than the safe window to stabilize after an external perturbation."""
from typing import Any


def audit(recovery: dict) -> list[dict[str, str]]:
    findings = []
    recovery_time = recovery.get("recovery_time_ms", 0)
    max_time = recovery.get("max_safe_recovery_ms")
    if max_time and recovery_time > max_time:
        findings.append({"severity": "critical", "issue": f"Recovery took {recovery_time}ms, exceeding the safe window of {max_time}ms."})
    if not recovery.get("recovered"):
        findings.append({"severity": "critical", "issue": "Robot did not recover balance after the perturbation."})
    return findings
