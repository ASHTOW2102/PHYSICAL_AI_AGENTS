# TrajectoryJerkLimitAudit

Flags planned joint trajectories containing jerk (rate of acceleration change) spikes above the mechanically safe limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
