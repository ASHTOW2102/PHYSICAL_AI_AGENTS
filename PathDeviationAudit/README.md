# PathDeviationAudit

Flags navigation controllers whose lateral deviation from the planned path exceeds the safety margin.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
