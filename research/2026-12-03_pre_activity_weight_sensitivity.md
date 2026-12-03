# Exploratory pre-period activity weighting sensitivity

Historical Phase 2 security panel SHA-256: 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. 2262 rows, including 68 provisionally treated. Restricting to 23 pre and 19 post observation days retains 68 treated and 2162 controls.

Differences in group weighted mean changes (percentage points):

| Pre-period trade count exponent | Hidden trade frequency | Hidden share volume |
|---|---:|---:|
|0|-3.519147|-2.598211|
|0.5|-3.471181|-2.261103|
|1|-2.699152|-1.005080|

These are unmatched descriptive contrasts, not causal estimates. Pre-period weights avoid using post-event activity to select weights. Trade-count weighting of share-volume ratios is not aggregate share-volume weighting. Equal day counts do not prove common calendars. No inference or treatment authentication is claimed.

Reproduction using the historical panel (not redistributed):

```python
import pandas as pd
import numpy as np
d = pd.read_csv("roundlot_phase2_security_panel.csv")
d = d[(d.days_pre == 23) & (d.days_post == 19)]
for p in [0, 0.5, 1]:
    a, b = d[d.treated == 1], d[d.treated == 0]
    print(p, [100*(np.average(a[y], weights=a.trades_pre**p)
                  - np.average(b[y], weights=b.trades_pre**p))
              for y in ["dr", "dv"]])
```

Manuscript interpretation: the magnitude of the descriptive contrast depends on the security weighting scheme, especially for hidden share volume. This motivates reporting multiple estimands rather than interpreting a single contrast as a reform effect.
