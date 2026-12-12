# BeltTensionLossAudit

Flags drive belts that have lost more tension than the safe operating margin allows.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
