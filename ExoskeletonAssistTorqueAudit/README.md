# ExoskeletonAssistTorqueAudit

Flags exoskeleton assist actuators commanding torque above the wearer-safe limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
