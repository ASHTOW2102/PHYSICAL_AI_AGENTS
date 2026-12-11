# ActuatorThermalThrottleAudit

Flags actuators running hot enough to trigger thermal throttling, which silently degrades commanded performance mid-task.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
