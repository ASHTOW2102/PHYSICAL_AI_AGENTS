"""Flags manipulator joints commanded past their mechanical travel limit, risking hard-stop damage."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("overtravel_deg", 0)
    limit = resource.get("max_overtravel_deg")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Joint overtravel of {value} exceeds the configured limit of {limit}."})
    return findings
