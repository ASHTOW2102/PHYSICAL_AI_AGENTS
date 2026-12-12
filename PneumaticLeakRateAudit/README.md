# PneumaticLeakRateAudit

Flags pneumatic actuator circuits leaking pressure faster than the safe operating rate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
