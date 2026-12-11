# KinematicSingularityProximityAudit

Flags manipulator trajectories passing close to kinematic singularities, where joint velocities can spike unpredictably.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
