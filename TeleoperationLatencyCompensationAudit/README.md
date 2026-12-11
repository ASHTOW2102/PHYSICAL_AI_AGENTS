# TeleoperationLatencyCompensationAudit

Flags teleoperated manipulation sessions where round-trip control latency exceeds the operator's safe reaction margin without predictive compensation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
