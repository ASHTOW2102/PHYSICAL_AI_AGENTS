# WorkspaceBoundaryViolationAudit

Flags end-effector trajectories that plan or execute motion outside the robot's validated safe workspace envelope.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
