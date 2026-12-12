"""Flags joint lubricant whose viscosity has degraded enough to risk increased wear and friction."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("viscosity_drop_pct", 0)
    limit = resource.get("max_viscosity_drop_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Lubricant viscosity drop of {value} exceeds the configured limit of {limit}."})
    return findings
