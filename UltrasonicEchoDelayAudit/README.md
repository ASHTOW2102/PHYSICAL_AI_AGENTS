# UltrasonicEchoDelayAudit

Flags ultrasonic ranging sensors whose echo delay exceeds the threshold for reliable obstacle detection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
