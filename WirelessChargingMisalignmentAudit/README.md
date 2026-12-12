# WirelessChargingMisalignmentAudit

Flags wireless charging docking attempts misaligned enough to drop charging efficiency below safe limits.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
