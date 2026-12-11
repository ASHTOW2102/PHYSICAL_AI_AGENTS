# FootContactPressureImbalanceAudit

Flags bipedal or quadrupedal stance phases where contact pressure is severely imbalanced across support feet, signaling instability.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
