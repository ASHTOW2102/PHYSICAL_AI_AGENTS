# ActuatorBacklashAudit

Flags geared actuators whose measured backlash exceeds the tolerance needed for precise positioning.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
