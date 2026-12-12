# RobotWirelessEstopDropoutAudit

Flags wireless emergency-stop links experiencing signal dropouts beyond the count considered safe.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
