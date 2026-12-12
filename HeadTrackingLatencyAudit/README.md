# HeadTrackingLatencyAudit

Flags head or gaze tracking subsystems whose latency exceeds the threshold needed for stable visual servoing.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
