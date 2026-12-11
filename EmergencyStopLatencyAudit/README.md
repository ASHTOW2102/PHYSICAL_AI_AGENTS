# EmergencyStopLatencyAudit

Flags emergency stop circuits whose measured actuation latency exceeds the certified safety response time.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
