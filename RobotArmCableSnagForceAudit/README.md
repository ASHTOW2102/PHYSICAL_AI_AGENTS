# RobotArmCableSnagForceAudit

Flags onboard cable routing experiencing snag forces during motion that exceed the safe tension limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
