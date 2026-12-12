# CoolingFanRPMDropAudit

Flags cooling fans whose RPM has dropped enough to risk thermal runaway in enclosed electronics.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
