# HydraulicPressureOverloadAudit

Flags hydraulic actuator circuits running above their rated pressure limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
