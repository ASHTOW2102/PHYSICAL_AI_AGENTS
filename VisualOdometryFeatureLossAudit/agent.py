"""Flags visual odometry pipelines losing tracked features at a rate that risks localization failure."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("feature_loss_pct", 0)
    limit = resource.get("max_feature_loss_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Visual odometry feature loss of {value} exceeds the configured limit of {limit}."})
    return findings
