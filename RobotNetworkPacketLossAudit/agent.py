"""Flags robot control network links whose packet loss exceeds the threshold safe for real-time control."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("packet_loss_pct", 0)
    limit = resource.get("max_packet_loss_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Network packet loss of {value} exceeds the configured limit of {limit}."})
    return findings
