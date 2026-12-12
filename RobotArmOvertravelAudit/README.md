# RobotArmOvertravelAudit

Flags manipulator joints commanded past their mechanical travel limit, risking hard-stop damage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
