# ForceControlOvershootAudit

Flags force-controlled manipulation tasks whose commanded force overshoots the setpoint beyond a safe margin.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
