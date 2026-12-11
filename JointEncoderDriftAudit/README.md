# JointEncoderDriftAudit

Flags joint position encoders whose readings have drifted from calibrated zero beyond a safe tolerance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
