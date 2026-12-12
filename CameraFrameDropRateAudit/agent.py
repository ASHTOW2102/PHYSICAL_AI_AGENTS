"""Flags vision pipelines dropping frames at a rate that degrades perception reliability."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("frame_drop_rate_pct", 0)
    limit = resource.get("max_frame_drop_rate_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Camera frame drop rate of {value} exceeds the configured limit of {limit}."})
    return findings
