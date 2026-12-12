# RobotArmJointPlayAudit

Flags manipulator joints whose mechanical play exceeds the tolerance needed for repeatable positioning.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
