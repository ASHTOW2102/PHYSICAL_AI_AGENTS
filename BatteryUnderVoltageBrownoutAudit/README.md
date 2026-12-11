# BatteryUnderVoltageBrownoutAudit

Flags battery-powered robots operating close to under-voltage brownout thresholds, which can cause mid-motion shutdowns.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
