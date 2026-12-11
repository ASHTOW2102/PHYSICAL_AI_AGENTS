# GripperForceOvershootAudit

Flags gripper grasp force commands that overshoot the force required to hold an object, risking damage to fragile payloads.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
