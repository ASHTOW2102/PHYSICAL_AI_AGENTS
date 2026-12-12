# RobotArmPayloadOscillationAudit

Flags end-effector payload oscillation after a move whose amplitude exceeds the settling tolerance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
