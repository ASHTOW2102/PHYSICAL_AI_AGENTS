# RobotArmStictionAudit

Flags manipulator joints whose static friction (stiction) exceeds the level that degrades fine force control.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
