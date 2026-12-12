# RobotPayloadSwayAudit

Flags carried payloads swaying with an amplitude that threatens manipulator or mobile base stability.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
