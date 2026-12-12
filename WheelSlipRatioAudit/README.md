# WheelSlipRatioAudit

Flags wheeled robots whose measured wheel slip ratio exceeds the safe traction threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
