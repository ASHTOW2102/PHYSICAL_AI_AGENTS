# StepperMissedStepAudit

Flags stepper motor drives accumulating missed steps beyond the threshold that causes positional drift.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
