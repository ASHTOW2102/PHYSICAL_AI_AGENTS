# CollisionAvoidanceMarginAudit

Flags planned motion trajectories whose minimum clearance to detected obstacles falls below the configured safety margin.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
