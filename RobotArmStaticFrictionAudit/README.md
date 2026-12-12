# RobotArmStaticFrictionAudit

Flags manipulator joints whose static friction torque exceeds the level that impairs low-force tasks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
