# MultiRobotCollisionZoneOverlapAudit

Flags shared workspace zones where multiple robots' planned motion volumes overlap beyond the safe margin.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
