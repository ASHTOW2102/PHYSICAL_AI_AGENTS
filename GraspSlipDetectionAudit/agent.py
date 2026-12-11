"""Flags grasp controllers lacking slip detection or responding too slowly to detected slip, risking dropped payloads."""
from typing import Any


def audit(grasp_controller: dict) -> list[dict[str, str]]:
    findings = []
    if not grasp_controller.get("slip_detection_enabled"):
        findings.append({"severity": "high", "issue": "Slip detection is not enabled for this grasp controller."})
    response_ms = grasp_controller.get("slip_response_time_ms")
    max_ms = grasp_controller.get("max_safe_response_ms")
    if response_ms and max_ms and response_ms > max_ms:
        findings.append({"severity": "critical", "issue": f"Slip response time {response_ms}ms exceeds the safe maximum {max_ms}ms."})
    return findings
