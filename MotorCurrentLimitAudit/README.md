# MotorCurrentLimitAudit

Flags motor drivers sustaining current draw above the continuous rating, risking winding damage even if instantaneous torque is within spec.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
