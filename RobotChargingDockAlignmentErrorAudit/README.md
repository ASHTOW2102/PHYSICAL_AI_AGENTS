# RobotChargingDockAlignmentErrorAudit

Flags autonomous charging dock approaches whose alignment error exceeds the tolerance for a safe connection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
