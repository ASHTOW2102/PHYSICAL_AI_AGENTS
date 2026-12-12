# ControlLoopJitterAudit

Flags real-time control loops whose timing jitter exceeds the margin needed for stable closed-loop control.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
