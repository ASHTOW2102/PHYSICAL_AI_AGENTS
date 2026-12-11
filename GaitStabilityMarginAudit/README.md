# GaitStabilityMarginAudit

Flags bipedal gait cycles where the zero moment point leaves the support polygon margin, risking a fall.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
