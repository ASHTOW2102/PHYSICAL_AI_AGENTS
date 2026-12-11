"""Flags bipedal gait cycles where the zero moment point leaves the support polygon margin, risking a fall."""
from typing import Any


def audit(gait_cycle: dict) -> list[dict[str, str]]:
    findings = []
    zmp_margin = gait_cycle.get("zmp_margin_mm")
    if zmp_margin is not None and zmp_margin < 0:
        findings.append({"severity": "critical", "issue": "Zero moment point has left the support polygon."})
    elif zmp_margin is not None and zmp_margin < 10:
        findings.append({"severity": "high", "issue": f"ZMP margin of {zmp_margin}mm is dangerously thin."})
    return findings
