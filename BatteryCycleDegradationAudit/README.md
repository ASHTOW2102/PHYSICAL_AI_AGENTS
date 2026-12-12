# BatteryCycleDegradationAudit

Flags battery packs that have exceeded their manufacturer-rated charge cycle count.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
