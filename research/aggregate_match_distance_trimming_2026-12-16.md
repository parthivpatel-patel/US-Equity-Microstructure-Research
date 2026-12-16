# Exploratory matching-distance trimming — 2026-12-16

The recovered aggregate CSV (SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb) contains 2,262 securities. Restricting to 23 pre and 19 post observations leaves 68 provisional treated and 2,162 controls. Global one-to-one matching on standardized pre-period hidden trade rate, hidden volume rate and log trade count is followed by distance trimming (not reoptimization).

| Maximum distance | Retained pairs | Trade rate contrast (pp) | Volume rate contrast (pp) |
|---|---:|---:|---:|
| 0.25 | 36 | -0.847299 | 0.016154 |
| 0.50 | 59 | -1.180678 | -0.183511 |
| 0.75 | 66 | -1.193428 | -0.405595 |
| 1.00 | 68 | -1.109265 | -0.222806 |

Manuscript interpretation: the volume contrast crosses zero when restricting to the closest 36 pairs, but the positive magnitude is negligible. Trimming changes the target population; this is not evidence of a positive causal effect. Thresholds are exploratory, not preregistered. Observation counts do not prove common dates. No temporal inference is possible from this aggregate file. Treatment labels and raw SEC provenance remain provisional. Exact ticker checks for BRK.A, SEB and BH returned no rows; this does not rule out aliases.

Reproduction (local input, no raw data redistributed):

```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
d = pd.read_csv("roundlot_phase2_security_panel.csv")
d = d[(d.days_pre == 23) & (d.days_post == 19)].copy()
d["log"] = np.log(d.trades_pre)
t, c = d[d.treated == 1], d[d.treated == 0]
cols = ["r_pre", "v_pre", "log"]
z = (d[cols] - d[cols].mean()) / d[cols].std()
dist = cdist(z.loc[t.index], z.loc[c.index])
a, b = linear_sum_assignment(dist)
for cutoff in [.25, .5, .75, 1]:
    k = dist[a,b] <= cutoff
    delta = t.iloc[a[k]][["dr","dv"]].to_numpy() - c.iloc[b[k]][["dr","dv"]].to_numpy()
    print(cutoff, k.sum(), 100 * delta.mean(axis=0))
```

Official source catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange (archive bytes not recovered).
