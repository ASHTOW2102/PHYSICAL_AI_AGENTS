# ForceTorqueSensorSaturationAudit

Flags wrist force-torque sensors reporting values at or near their saturation limit during contact tasks, where readings become unreliable.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
