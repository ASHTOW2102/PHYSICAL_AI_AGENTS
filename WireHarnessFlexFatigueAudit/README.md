# WireHarnessFlexFatigueAudit

Flags robot wire harnesses that have exceeded their rated flex-fatigue cycle count.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
