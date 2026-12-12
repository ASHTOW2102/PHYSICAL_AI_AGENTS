# ThermalPasteAgingAudit

Flags onboard compute modules whose thermal interface resistance has increased enough to risk overheating.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
