# ActuatorStartupSurgeAudit

Flags actuator startup current surges exceeding the limit the power supply or fuse is rated for.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
