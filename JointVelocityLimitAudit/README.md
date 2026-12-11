# JointVelocityLimitAudit

Flags commanded joint velocities that exceed the safe operating limit, especially during human-proximate operation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
