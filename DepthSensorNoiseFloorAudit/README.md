# DepthSensorNoiseFloorAudit

Flags depth sensors whose measurement noise floor exceeds the level safe for precision manipulation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
