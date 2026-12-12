# RobotGripperMisalignmentAudit

Flags gripper approach poses misaligned with the target object beyond the safe grasp tolerance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
