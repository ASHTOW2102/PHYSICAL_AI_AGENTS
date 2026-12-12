# RobotJointLubricantDegradationAudit

Flags joint lubricant whose viscosity has degraded enough to risk increased wear and friction.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
