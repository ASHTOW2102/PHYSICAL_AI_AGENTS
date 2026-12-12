# ProximitySensorBlindSpotAudit

Flags proximity sensor arrays whose combined blind spot exceeds the safe coverage gap.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
