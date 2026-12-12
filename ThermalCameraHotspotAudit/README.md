# ThermalCameraHotspotAudit

Flags thermal imaging readings on the robot body exceeding the safe hotspot temperature.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
