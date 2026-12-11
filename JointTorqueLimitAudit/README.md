# JointTorqueLimitAudit

Flags robot joints commanded or measured above their rated torque limit, risking actuator damage or unsafe motion.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
