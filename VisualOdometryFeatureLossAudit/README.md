# VisualOdometryFeatureLossAudit

Flags visual odometry pipelines losing tracked features at a rate that risks localization failure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
