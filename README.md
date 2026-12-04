# Media Dataset Freshness Monitor

Evaluate one expected date partition for each dataset and trace incident causes through upstream dependencies. The demo uses a fixed UTC evaluation time and a synthetic manifest. A cycle or unknown dependency is rejected.

```mermaid
flowchart TD
  Plays["Plays · stale"] --> Engagement["Daily engagement · impacted"]
  Catalog["Catalog · missing"] --> Engagement
```

Run `python demo.py` with Python 3.12 or later. The expected incident report flags plays as stale and catalog as missing. Daily engagement has a fresh partition but is affected by both upstream incidents. See [captured output](example-output.txt).
