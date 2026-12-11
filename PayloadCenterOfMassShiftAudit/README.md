# PayloadCenterOfMassShiftAudit

Flags manipulation tasks where an unmodeled payload shifts the robot's center of mass enough to threaten stability margins.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
