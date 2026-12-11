# IMUDriftCompensationAudit

Flags IMU-based orientation estimators where accumulated drift is not being corrected by a complementary sensor fusion source.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
