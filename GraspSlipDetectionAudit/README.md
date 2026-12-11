# GraspSlipDetectionAudit

Flags grasp controllers lacking slip detection or responding too slowly to detected slip, risking dropped payloads.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
