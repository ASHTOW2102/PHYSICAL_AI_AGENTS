# ConveyorBeltOverspeedAudit

Flags conveyor systems running faster than the rated safe belt speed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
