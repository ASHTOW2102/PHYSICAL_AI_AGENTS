"""Flags planned joint trajectories containing jerk (rate of acceleration change) spikes above the mechanically safe limit."""
from typing import Any


def audit(trajectory: dict) -> list[dict[str, str]]:
    findings = []
    peak_jerk = trajectory.get("peak_jerk", 0)
    limit = trajectory.get("jerk_limit")
    if limit and peak_jerk > limit:
        findings.append({"severity": "medium", "issue": f"Peak jerk {peak_jerk} exceeds the configured limit {limit}."})
    if limit and trajectory.get("carries_fragile_payload") and peak_jerk > limit * 0.5:
        findings.append({"severity": "high", "issue": "Jerk exceeds half the limit while carrying a fragile payload."})
    return findings
