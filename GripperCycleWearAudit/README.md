# GripperCycleWearAudit

Flags grippers that have exceeded their rated actuation cycle count without inspection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
