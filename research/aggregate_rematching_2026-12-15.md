# Exploratory aggregate rematching — 2026-12-15

Recovered input: roundlot_phase2_security_panel.csv, SHA-256 2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb. This fingerprint does not establish SEC provenance. Official catalog: https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange.

Restrict to 23 pre and 19 post observations (counts do not prove common dates). Match three unique controls per provisional treated security by globally minimizing Euclidean distance on pooled standardized pre-period hidden trade rate, hidden volume rate and log(1+trade count). This is a new exploratory cohort, not recovery of the historical matched cohort. 68 treated and 204 controls. Equal-weighted change contrasts: hidden trade -2.193469 pp, hidden volume -1.228434 pp. Pooled-SD standardized mean gaps before matching: 1.491259, 1.951134, 1.098273; after: 0.195307, 0.310150, 0.416372. Maximum assigned distance 1.621331. Residual imbalance is substantial; no causal or inferential claim. Date-level data, treatment authentication and original matching membership remain unavailable.

Reproduction (Python, pandas, numpy, scipy):

```python
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
d = pd.read_csv("roundlot_phase2_security_panel.csv")
d = d[(d.days_pre == 23) & (d.days_post == 19)].copy()
x = np.column_stack([d.r_pre, d.v_pre, np.log1p(d.trades_pre)])
x = (x - x.mean(0)) / x.std(0)
t = d.treated == 1
a, b = d[t], d[~t]
dist = cdist(x[t], x[~t])
i, j = linear_sum_assignment(np.repeat(dist, 3, axis=0))
c = b.iloc[j]
print(len(a), len(c))
print(100 * (a[["dr","dv"]].mean() - c[["dr","dv"]].mean()))
print(x[t].mean(0) - x[~t].mean(0))
print(x[t].mean(0) - x[~t][j].mean(0))
print(dist[i//3,j].max())
```
