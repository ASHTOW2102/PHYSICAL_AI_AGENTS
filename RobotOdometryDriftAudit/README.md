# RobotOdometryDriftAudit

Flags wheel or leg odometry whose accumulated drift exceeds the threshold requiring relocalization.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
