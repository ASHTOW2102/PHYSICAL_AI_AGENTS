# SensorFusionLatencyAudit

Flags multi-sensor fusion pipelines whose output latency exceeds the control loop's real-time budget.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
