# ArmCollisionForceAudit

Flags manipulator collisions where the measured contact force exceeds the human-safe interaction limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
