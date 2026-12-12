# RobotFallDetectionLatencyAudit

Flags fall-detection routines whose response latency exceeds the window needed to trigger protective action.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
