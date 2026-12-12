# ServoDutyCycleOverrunAudit

Flags servo motors sustaining a duty cycle above the manufacturer's rated continuous limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
