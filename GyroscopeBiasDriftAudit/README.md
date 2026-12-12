# GyroscopeBiasDriftAudit

Flags gyroscopes whose bias drift rate exceeds the level that orientation estimation can safely tolerate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
