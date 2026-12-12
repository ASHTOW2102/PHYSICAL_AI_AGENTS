# ChassisVibrationAudit

Flags chassis-mounted sensors measuring vibration beyond the level considered safe for onboard electronics.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
