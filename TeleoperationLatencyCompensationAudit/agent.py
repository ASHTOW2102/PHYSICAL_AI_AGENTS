"""Flags teleoperated manipulation sessions where round-trip control latency exceeds the operator's safe reaction margin without predictive compensation."""
from typing import Any


def audit(session: dict) -> list[dict[str, str]]:
    findings = []
    latency_ms = session.get("round_trip_latency_ms", 0)
    safe_margin_ms = session.get("safe_reaction_margin_ms")
    if safe_margin_ms and latency_ms > safe_margin_ms and not session.get("predictive_compensation_enabled"):
        findings.append({"severity": "high", "issue": f"Latency {latency_ms}ms exceeds the safe margin {safe_margin_ms}ms with no predictive compensation."})
    if latency_ms > session.get("hard_cutoff_ms", float("inf")):
        findings.append({"severity": "critical", "issue": "Latency exceeds the hard cutoff; teleoperation should be suspended."})
    return findings
