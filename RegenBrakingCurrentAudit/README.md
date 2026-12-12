# RegenBrakingCurrentAudit

Flags regenerative braking circuits returning current above the battery's safe charge-acceptance limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
