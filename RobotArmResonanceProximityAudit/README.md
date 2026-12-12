# RobotArmResonanceProximityAudit

Flags manipulator trajectories commanding frequencies too close to a structural resonance mode.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
