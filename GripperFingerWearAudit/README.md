# GripperFingerWearAudit

Flags gripper finger surfaces worn beyond the percentage considered safe for reliable grasp friction.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
