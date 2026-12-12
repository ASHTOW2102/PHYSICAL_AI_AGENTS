# MotorBackEMFAudit

Flags motors generating back-EMF above the level the drive electronics are rated to absorb.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
