"""Flags gyroscopes whose bias drift rate exceeds the level that orientation estimation can safely tolerate."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("bias_drift_deg_hr", 0)
    limit = resource.get("max_bias_drift_deg_hr")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Gyroscope bias drift of {value} exceeds the configured limit of {limit}."})
    return findings
