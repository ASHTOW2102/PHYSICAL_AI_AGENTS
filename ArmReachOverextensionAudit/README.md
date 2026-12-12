# ArmReachOverextensionAudit

Flags manipulator commands that extend the arm beyond its mechanically rated reach.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
