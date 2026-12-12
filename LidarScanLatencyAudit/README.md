# LidarScanLatencyAudit

Flags LIDAR scan pipelines whose end-to-end latency exceeds the real-time safety budget.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
