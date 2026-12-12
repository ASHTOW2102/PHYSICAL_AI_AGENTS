# SuctionGripperVacuumLossAudit

Flags vacuum gripper circuits losing more suction pressure than the safe hold margin allows.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
