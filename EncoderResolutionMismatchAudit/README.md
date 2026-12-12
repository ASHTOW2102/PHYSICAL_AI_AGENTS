# EncoderResolutionMismatchAudit

Flags joint encoders whose effective resolution error exceeds the tolerance required by the control loop.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
