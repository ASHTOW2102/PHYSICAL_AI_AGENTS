# RobotNetworkPacketLossAudit

Flags robot control network links whose packet loss exceeds the threshold safe for real-time control.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
