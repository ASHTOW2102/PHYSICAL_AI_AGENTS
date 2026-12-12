# MagnetometerInterferenceAudit

Flags magnetometers reading magnetic interference above the level that corrupts heading estimates.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
