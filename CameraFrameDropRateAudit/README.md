# CameraFrameDropRateAudit

Flags vision pipelines dropping frames at a rate that degrades perception reliability.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
