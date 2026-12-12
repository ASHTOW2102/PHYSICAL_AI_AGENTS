# SafetyLightCurtainResponseAudit

Flags safety light curtains whose measured response time exceeds the certified maximum.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
