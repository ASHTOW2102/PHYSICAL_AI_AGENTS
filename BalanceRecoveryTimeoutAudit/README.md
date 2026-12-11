# BalanceRecoveryTimeoutAudit

Flags balance recovery controllers that take longer than the safe window to stabilize after an external perturbation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
