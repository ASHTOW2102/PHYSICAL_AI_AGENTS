"""Flags bipedal or quadrupedal stance phases where contact pressure is severely imbalanced across support feet, signaling instability."""
from typing import Any


def audit(stance: dict) -> list[dict[str, str]]:
    findings = []
    pressures = stance.get("contact_pressures_n", [])
    if pressures and max(pressures) > 0:
        imbalance_ratio = max(pressures) / (min(pressures) + 1e-6)
        if imbalance_ratio > stance.get("max_safe_imbalance_ratio", 5):
            findings.append({"severity": "high", "issue": f"Contact pressure imbalance ratio {imbalance_ratio:.1f} exceeds the safe ratio."})
    if any(p == 0 for p in pressures) and stance.get("expected_all_contacts"):
        findings.append({"severity": "critical", "issue": "At least one expected support contact reports zero pressure."})
    return findings
